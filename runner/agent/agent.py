"""One-case execution agent. It never receives expected outputs or other cases."""
from __future__ import annotations

import json
import os
import resource
import selectors
import signal
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import Callable

INPUT_PATH = Path("/runner-input")
WORK_PATH = Path("/tmp/work")


def _limits(memory_mb: int, cpu_seconds: int, language: str) -> Callable[[], None]:
    def apply() -> None:
        resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
        resource.setrlimit(resource.RLIMIT_FSIZE, (8 * 1024 * 1024, 8 * 1024 * 1024))
        resource.setrlimit(resource.RLIMIT_NOFILE, (64, 64))
        # GitHub-hosted CI runs many subprocesses under one shared UID; applying
        # RLIMIT_NPROC there can prevent javac/node/g++ from starting. Production
        # execution Pods use the dedicated non-root UID 10001, so retain the
        # per-UID process cap in the isolated runtime where it is meaningful.
        if os.getuid() == 10001:
            resource.setrlimit(resource.RLIMIT_NPROC, (32, 32))
        resource.setrlimit(resource.RLIMIT_CPU, (max(2, cpu_seconds + 1), max(3, cpu_seconds + 2)))
        # Java and Node apply heap/old-space caps with runtime flags; RLIMIT_AS is
        # appropriate for Python/C++ where virtual address-space use is predictable.
        if language in {"python", "cpp"}:
            cap = (memory_mb + 96) * 1024 * 1024
            resource.setrlimit(resource.RLIMIT_AS, (cap, cap))
    return apply


def _kill_group(process: subprocess.Popen[bytes]) -> None:
    try:
        os.killpg(process.pid, signal.SIGKILL)
    except ProcessLookupError:
        pass


def _cgroup_oom_kill_count() -> int:
    """Read the cgroup-v2 OOM kill counter when exposed by the runtime."""
    try:
        for line in Path("/sys/fs/cgroup/memory.events").read_text(encoding="ascii").splitlines():
            parts = line.split()
            if len(parts) == 2 and parts[0] == "oom_kill":
                return int(parts[1])
    except (OSError, ValueError):
        pass
    return 0


def _peak_memory_kb(pid: int, peak: int) -> int:
    try:
        for line in Path(f"/proc/{pid}/status").read_text(encoding="ascii", errors="ignore").splitlines():
            if line.startswith("VmHWM:"):
                peak = max(peak, int(line.split()[1]))
                break
    except (OSError, ValueError, IndexError):
        pass
    return peak


def run_bounded(
    command: list[str], *, stdin_bytes: bytes, cwd: Path, timeout_ms: int,
    output_limit: int, memory_mb: int, language: str,
) -> dict:
    """Run a process group with bounded time and pipe capture; no shell is used."""
    with tempfile.TemporaryFile(dir=cwd) as input_file:
        input_file.write(stdin_bytes)
        input_file.seek(0)
        start = time.monotonic()
        oom_kills_before = _cgroup_oom_kill_count()
        try:
            process = subprocess.Popen(
                command, cwd=cwd, stdin=input_file, stdout=subprocess.PIPE,
                stderr=subprocess.PIPE, start_new_session=True,
                preexec_fn=_limits(memory_mb, max(1, (timeout_ms + 999) // 1000), language),
                close_fds=True,
            )
        except (OSError, ValueError):
            return {"status": "RUNTIME_ERROR", "stdout": "", "stderr": "", "exitCode": 127,
                    "executionTimeMs": 0, "memoryMb": 0}

        selector = selectors.DefaultSelector()
        assert process.stdout is not None and process.stderr is not None
        for pipe, label in ((process.stdout, "stdout"), (process.stderr, "stderr")):
            os.set_blocking(pipe.fileno(), False)
            selector.register(pipe, selectors.EVENT_READ, label)
        buffers = {"stdout": bytearray(), "stderr": bytearray()}
        deadline = start + timeout_ms / 1000
        peak_kb = 0
        outcome = "COMPLETED"
        while selector.get_map():
            peak_kb = max(peak_kb, _peak_memory_kb(process.pid, peak_kb))
            remaining = deadline - time.monotonic()
            # Kill the process group even when its leader has already exited: a
            # forked child may still hold stdout/stderr open or continue running.
            if remaining <= 0 and outcome == "COMPLETED":
                outcome = "TIME_LIMIT_EXCEEDED"
                _kill_group(process)
            events = selector.select(max(0.0, min(0.05, remaining)))
            for key, _ in events:
                pipe = key.fileobj
                label = key.data
                try:
                    chunk = os.read(pipe.fileno(), 65_536)
                except BlockingIOError:
                    continue
                if not chunk:
                    selector.unregister(pipe)
                    pipe.close()
                    continue
                target = buffers[label]
                total_size = len(buffers["stdout"]) + len(buffers["stderr"])
                remaining_output = max(0, output_limit + 1 - total_size)
                target.extend(chunk[:remaining_output])
                if total_size + len(chunk) > output_limit:
                    outcome = "OUTPUT_LIMIT_EXCEEDED"
                    _kill_group(process)
            if process.poll() is not None and not events and selector.get_map():
                # Pipes can still contain buffered data; selector will signal until EOF.
                continue
        selector.close()
        try:
            exit_code = process.wait(timeout=1)
        except subprocess.TimeoutExpired:
            _kill_group(process)
            exit_code = process.wait(timeout=1)
        # A learner process can exit after spawning background children. Remove
        # every remaining member of its process group before returning a verdict.
        _kill_group(process)
        elapsed = max(0, round((time.monotonic() - start) * 1000))
        memory_mb = max(0, (peak_kb + 1023) // 1024)
        stderr_text = buffers["stderr"].decode("utf-8", errors="replace")
        oom_kills_after = _cgroup_oom_kill_count()
        if outcome == "COMPLETED" and oom_kills_after > oom_kills_before:
            outcome = "MEMORY_LIMIT_EXCEEDED"
        elif outcome == "COMPLETED" and exit_code == -signal.SIGXCPU:
            outcome = "TIME_LIMIT_EXCEEDED"
        elif outcome == "COMPLETED" and exit_code != 0:
            lowered = stderr_text.lower()
            if "memoryerror" in lowered or "bad_alloc" in lowered or "out of memory" in lowered:
                outcome = "MEMORY_LIMIT_EXCEEDED"
            else:
                outcome = "RUNTIME_ERROR"
        return {
            "status": outcome,
            "stdout": buffers["stdout"].decode("utf-8", errors="replace"),
            "stderr": stderr_text,
            "exitCode": exit_code,
            "executionTimeMs": min(elapsed, 60_000),
            "memoryMb": min(memory_mb, 4096),
        }


def _compile_and_run(request: dict, time_limit_ms: int, memory_mb: int,
                     output_limit: int, compile_timeout_ms: int) -> dict:
    language = request["language"]
    source = request["source_code"]
    stdin = request["stdin_data"].encode("utf-8")
    WORK_PATH.mkdir(mode=0o700, parents=True, exist_ok=True)

    if language == "python":
        source_file = WORK_PATH / "main.py"
        source_file.write_text(source, encoding="utf-8")
        # CPython executes source directly, so without a separate syntax phase a
        # SyntaxError is misreported as a runtime error. The built-in compile()
        # creates a code object but never evaluates it; keeping this check in the
        # already isolated agent avoids spawning a second interpreter just to parse
        # source. The Job's activeDeadlineSeconds and cgroup remain the outer bounds.
        try:
            compile(source, str(source_file), "exec")
        except (SyntaxError, ValueError, OverflowError, RecursionError, MemoryError):
            return {"compileStatus": "COMPILE_ERROR", "compilerMessage": "", "results": []}
        command = ["python3", "-I", "-S", str(source_file)]
    elif language == "javascript":
        source_file = WORK_PATH / "main.js"
        source_file.write_text(source, encoding="utf-8")
        # Node also accepts syntax-invalid source until it attempts execution.
        # --check validates the exact file in CommonJS mode without running it.
        compile_result = run_bounded(
            ["node", "--check", str(source_file)], stdin_bytes=b"", cwd=WORK_PATH,
            timeout_ms=compile_timeout_ms, output_limit=output_limit,
            memory_mb=max(256, memory_mb), language="javascript",
        )
        if compile_result["status"] != "COMPLETED" or compile_result["exitCode"] != 0:
            return {"compileStatus": "COMPILE_ERROR", "compilerMessage": "", "results": []}
        command = ["node", "--max-old-space-size=" + str(max(16, memory_mb - 48)), "--max-semi-space-size=4", str(source_file)]
    elif language == "java":
        source_file = WORK_PATH / "Main.java"
        source_file.write_text(source, encoding="utf-8")
        compile_result = run_bounded(
            ["javac", "-encoding", "UTF-8", "-J-Xmx256m", "Main.java"],
            stdin_bytes=b"", cwd=WORK_PATH, timeout_ms=compile_timeout_ms,
            output_limit=output_limit, memory_mb=max(256, memory_mb), language="java",
        )
        if compile_result["status"] != "COMPLETED" or compile_result["exitCode"] != 0:
            return {"compileStatus": "COMPILE_ERROR", "compilerMessage": "", "results": []}
        command = ["java", "-Xms8m", f"-Xmx{max(16, memory_mb - 48)}m",
                   "-XX:MaxMetaspaceSize=48m", "-XX:ReservedCodeCacheSize=16m", "-XX:+UseSerialGC",
                   "-XX:-UsePerfData", "-cp", str(WORK_PATH), "Main"]
    elif language == "cpp":
        source_file = WORK_PATH / "main.cpp"
        source_file.write_text(source, encoding="utf-8")
        compile_result = run_bounded(
            ["g++", "-std=c++20", "-O2", "-pipe", "-s", "main.cpp", "-o", "program"],
            stdin_bytes=b"", cwd=WORK_PATH, timeout_ms=compile_timeout_ms,
            output_limit=output_limit, memory_mb=max(256, memory_mb), language="cpp",
        )
        if compile_result["status"] != "COMPLETED" or compile_result["exitCode"] != 0:
            return {"compileStatus": "COMPILE_ERROR", "compilerMessage": "", "results": []}
        command = [str(WORK_PATH / "program")]
    else:
        return {"compileStatus": "COMPILE_ERROR", "compilerMessage": "", "results": []}

    result = run_bounded(command, stdin_bytes=stdin, cwd=WORK_PATH, timeout_ms=time_limit_ms,
                         output_limit=output_limit, memory_mb=memory_mb, language=language)
    return {"compileStatus": "SUCCESS", "compilerMessage": "", "result": result}


def main() -> None:
    try:
        request = {
            "source_code": (INPUT_PATH / "source_code").read_text(encoding="utf-8"),
            "stdin_data": (INPUT_PATH / "stdin_data").read_text(encoding="utf-8"),
            "language": (INPUT_PATH / "language").read_text(encoding="ascii"),
        }
        limits = {
            "time_limit_ms": int(os.environ["RUNNER_TIME_LIMIT_MS"]),
            "memory_limit_mb": int(os.environ["RUNNER_MEMORY_LIMIT_MB"]),
            "output_limit_bytes": int(os.environ["RUNNER_OUTPUT_LIMIT_BYTES"]),
            "compile_timeout_ms": int(os.environ["RUNNER_COMPILE_TIMEOUT_MS"]),
        }
        result = _compile_and_run(
            request, limits["time_limit_ms"], limits["memory_limit_mb"],
            limits["output_limit_bytes"], limits["compile_timeout_ms"],
        )
        print(json.dumps(result, ensure_ascii=False, separators=(",", ":")), flush=True)
    except BaseException:
        # The outer runner returns a generic failure. Never print source, input or stack traces.
        print(json.dumps({"compileStatus": "SUCCESS", "compilerMessage": "", "result": {
            "status": "RUNTIME_ERROR", "stdout": "", "stderr": "", "exitCode": 127,
            "executionTimeMs": 0, "memoryMb": 0,
        }}, separators=(",", ":")), flush=True)


if __name__ == "__main__":
    main()
