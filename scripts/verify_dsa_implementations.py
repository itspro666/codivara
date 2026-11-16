#!/usr/bin/env python3
"""Execute every DSA language sample and compare its exact output."""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
import importlib.util
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("dsa_seed", ROOT / "scripts/build_dsa_migration.py")
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("Could not load the DSA curriculum source definitions")
SEED = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(SEED)
EXPANSION_SPEC = importlib.util.spec_from_file_location("dsa_implementation_expansion", ROOT / "scripts/build_dsa_implementation_expansion.py")
if EXPANSION_SPEC is None or EXPANSION_SPEC.loader is None:
    raise RuntimeError("Could not load the DSA implementation expansion definitions")
EXPANSION = importlib.util.module_from_spec(EXPANSION_SPEC)
EXPANSION_SPEC.loader.exec_module(EXPANSION)
EXPANSION_V18_SPEC = importlib.util.spec_from_file_location("dsa_implementation_expansion_v18", ROOT / "scripts/build_dsa_implementation_expansion_v18.py")
if EXPANSION_V18_SPEC is None or EXPANSION_V18_SPEC.loader is None:
    raise RuntimeError("Could not load the V18 DSA implementation expansion definitions")
EXPANSION_V18 = importlib.util.module_from_spec(EXPANSION_V18_SPEC)
EXPANSION_V18_SPEC.loader.exec_module(EXPANSION_V18)
EXPANSION_V22_SPEC = importlib.util.spec_from_file_location("dsa_implementation_expansion_v22", ROOT / "scripts/build_dsa_implementation_expansion_v22.py")
if EXPANSION_V22_SPEC is None or EXPANSION_V22_SPEC.loader is None:
    raise RuntimeError("Could not load the V22 DSA implementation expansion definitions")
EXPANSION_V22 = importlib.util.module_from_spec(EXPANSION_V22_SPEC)
EXPANSION_V22_SPEC.loader.exec_module(EXPANSION_V22)
ALL_IMPLEMENTATIONS = {**SEED.IMPLEMENTATIONS, **EXPANSION.IMPLEMENTATIONS, **EXPANSION_V18.IMPLEMENTATIONS, **EXPANSION_V22.IMPLEMENTATIONS}


def run(command: list[str], cwd: Path) -> str:
    result = subprocess.run(command, cwd=cwd, text=True, capture_output=True, timeout=25, check=False)
    if result.returncode != 0:
        raise RuntimeError(f"Command failed ({result.returncode}): {' '.join(command)}\n{result.stderr}")
    return result.stdout


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--allow-missing-toolchains", action="store_true", help="run available runtimes and report unavailable language fixtures as pending")
    parser.add_argument("--topic", action="append", dest="topics", help="verify only the named topic (repeatable)")
    parser.add_argument(
        "--jobs", type=int, default=4,
        help="maximum number of independent sample programs to execute concurrently (1-8; default: 4)",
    )
    args = parser.parse_args()
    if not 1 <= args.jobs <= 8:
        raise SystemExit("--jobs must be between 1 and 8")
    required = {"python3": "python3", "javac": "javac", "java": "java", "g++": "g++", "node": "node"}
    missing = [name for name, command in required.items() if shutil.which(command) is None]
    if missing and not args.allow_missing_toolchains:
        raise SystemExit("Missing DSA sample toolchains: " + ", ".join(missing))

    selected = {topic: languages for topic, languages in ALL_IMPLEMENTATIONS.items() if not args.topics or topic in args.topics}
    unknown = set(args.topics or []) - set(ALL_IMPLEMENTATIONS)
    if unknown:
        raise SystemExit("Unknown DSA implementation topic(s): " + ", ".join(sorted(unknown)))

    # Compile the Java examples together once. This keeps the complete 144-example
    # verification bounded while preserving one isolated run per teaching fixture.
    checks = 0
    skipped = 0
    with tempfile.TemporaryDirectory(prefix="codivara-dsa-verify-") as temp:
        work = Path(temp)
        java_sources = []
        java_cases = []
        cpp_cases = []
        for topic, languages in selected.items():
            for language, (version, filename, source, expected) in languages.items():
                folder = work / topic / language
                folder.mkdir(parents=True, exist_ok=True)
                source_path = folder / filename
                source_path.write_text(source, encoding="utf-8", newline="\n")
                if language == "java":
                    java_sources.append(str(source_path))
                    java_cases.append((topic, version, Path(filename).stem, expected))
                elif language == "cpp":
                    cpp_cases.append((topic, version, filename, folder, folder / "sample"))

        java_classes = work / "java-classes"
        if java_sources and shutil.which("javac") and shutil.which("java"):
            java_classes.mkdir()
            run(["javac", "-encoding", "UTF-8", "-d", str(java_classes), *java_sources], work)
        elif java_sources:
            skipped += len(java_sources)
            for topic, version, class_name, _expected in java_cases:
                print(f"PENDING {topic}/java: javac/java toolchain unavailable in this environment")

        if cpp_cases and shutil.which("g++"):
            def compile_cpp(case):
                _topic, _version, filename, folder, binary = case
                run(["g++", "-std=c++20", "-Wall", "-Wextra", "-Werror", filename, "-o", str(binary)], folder)
            with ThreadPoolExecutor(max_workers=min(4, len(cpp_cases))) as pool:
                list(pool.map(compile_cpp, cpp_cases))
        elif cpp_cases:
            skipped += len(cpp_cases)
            for topic, version, _filename, _folder, _binary in cpp_cases:
                print(f"PENDING {topic}/cpp: g++ toolchain unavailable in this environment")

        # The fixtures are independent teaching examples. Execute them in a small,
        # bounded pool so a complete 144-program run does not spend minutes starting
        # one short-lived JVM/Node process after another. Compilers and shared Java
        # class output are finished before this phase; each program runs in its own
        # topic/language directory.
        executable_cases = []
        for topic, languages in selected.items():
            for language, (version, filename, _source, expected) in languages.items():
                folder = work / topic / language
                if language == "java":
                    if shutil.which("javac") is None or shutil.which("java") is None:
                        skipped += 1
                        print(f"PENDING {topic}/{language}: javac/java toolchain unavailable in this environment")
                        continue
                    command = ["java", "-cp", str(java_classes), Path(filename).stem]
                elif language == "python":
                    if shutil.which("python3") is None:
                        skipped += 1
                        print(f"PENDING {topic}/{language}: python3 toolchain unavailable in this environment")
                        continue
                    command = ["python3", filename]
                elif language == "javascript":
                    if shutil.which("node") is None:
                        skipped += 1
                        print(f"PENDING {topic}/{language}: node toolchain unavailable in this environment")
                        continue
                    command = ["node", filename]
                elif language == "cpp":
                    if shutil.which("g++") is None:
                        skipped += 1
                        print(f"PENDING {topic}/{language}: g++ toolchain unavailable in this environment")
                        continue
                    command = [str(folder / "sample")]
                else:
                    raise AssertionError(f"Unsupported language fixture: {language}")
                executable_cases.append((topic, language, version, expected, command, folder))

        def execute_case(case):
            topic, language, version, expected, command, folder = case
            actual = run(command, folder)
            if actual != expected:
                raise AssertionError(
                    f"{topic}/{language} output mismatch\nExpected: {expected!r}\nActual:   {actual!r}"
                )
            return topic, language, version

        workers = min(args.jobs, len(executable_cases)) or 1
        with ThreadPoolExecutor(max_workers=workers) as pool:
            for topic, language, version in pool.map(execute_case, executable_cases):
                checks += 1
                print(f"PASS {topic}/{language} ({version})")
    expected_count = sum(len(languages) for languages in selected.values())
    if checks + skipped != expected_count:
        raise AssertionError(f"Expected {expected_count} examples; verified {checks}; pending {skipped}")
    print(f"DSA implementation verification: {checks} programs passed; {skipped} pending; 0 failures")
    if skipped:
        print("Pending fixtures require the complete CI compiler toolchain before approval.")


if __name__ == "__main__":
    main()
