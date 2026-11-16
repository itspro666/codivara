from __future__ import annotations

import shutil
import sys
import tempfile
import time
import unittest
from pathlib import Path

from runner.agent.agent import run_bounded


class AgentLimitTests(unittest.TestCase):
    def test_stdout_flood_is_cut_off_at_configured_limit(self):
        with tempfile.TemporaryDirectory() as temp:
            result = run_bounded([sys.executable, "-c", "print('x' * 10000)"], stdin_bytes=b"",
                                 cwd=Path(temp), timeout_ms=3000, output_limit=256,
                                 memory_mb=512, language="python")
        self.assertEqual(result["status"], "OUTPUT_LIMIT_EXCEEDED")
        self.assertLessEqual(len(result["stdout"].encode("utf-8")), 257)

    def test_background_child_is_killed_when_parent_exits(self):
        with tempfile.TemporaryDirectory() as temp:
            marker = Path(temp) / "child-survived.txt"
            child = (
                "import pathlib,time; time.sleep(0.6); "
                f"pathlib.Path({str(marker)!r}).write_text('alive')"
            )
            parent = (
                "import subprocess,sys; "
                f"subprocess.Popen([sys.executable,'-c',{child!r}], "
                "stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)"
            )
            result = run_bounded([sys.executable, "-c", parent], stdin_bytes=b"",
                                 cwd=Path(temp), timeout_ms=3000, output_limit=512,
                                 memory_mb=512, language="python")
            time.sleep(0.8)
            self.assertEqual(result["status"], "COMPLETED")
            self.assertFalse(marker.exists(), "background child must not outlive its parent execution")

    def test_combined_stdout_and_stderr_share_one_output_budget(self):
        with tempfile.TemporaryDirectory() as temp:
            code = "import sys; sys.stdout.write('o'*200); sys.stderr.write('e'*200); sys.stdout.flush(); sys.stderr.flush()"
            result = run_bounded([sys.executable, "-c", code], stdin_bytes=b"",
                                 cwd=Path(temp), timeout_ms=3000, output_limit=256,
                                 memory_mb=512, language="python")
        combined = len(result["stdout"].encode()) + len(result["stderr"].encode())
        self.assertEqual(result["status"], "OUTPUT_LIMIT_EXCEEDED")
        self.assertLessEqual(combined, 257)

    def test_wall_clock_timeout_kills_the_child_process(self):
        with tempfile.TemporaryDirectory() as temp:
            result = run_bounded([sys.executable, "-c", "import time; time.sleep(5)"], stdin_bytes=b"",
                                 cwd=Path(temp), timeout_ms=100, output_limit=256,
                                 memory_mb=512, language="python")
        self.assertEqual(result["status"], "TIME_LIMIT_EXCEEDED")
        self.assertLess(result["executionTimeMs"], 2000)

    def test_python_syntax_error_is_reported_as_compile_error(self):
        from runner.agent import agent

        if shutil.which("python3") is None:
            self.skipTest("Python 3 is unavailable")
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            agent.WORK_PATH = root / "work"
            marker = root / "must-not-run.txt"
            invalid_source = (
                "from pathlib import Path\n"
                f"Path({str(marker)!r}).write_text('executed')\n"
                "def broken(:\n    pass\n"
            )
            result = agent._compile_and_run(
                {"language": "python", "source_code": invalid_source, "stdin_data": ""},
                time_limit_ms=1000, memory_mb=128, output_limit=4096, compile_timeout_ms=5000,
            )
            self.assertFalse(marker.exists(), "compile validation must not execute learner source")
        self.assertEqual(result["compileStatus"], "COMPILE_ERROR")
        self.assertEqual(result["results"], [])

    def test_python_runtime_exception_remains_a_runtime_error(self):
        from runner.agent import agent

        if shutil.which("python3") is None:
            self.skipTest("Python 3 is unavailable")
        with tempfile.TemporaryDirectory() as temp:
            agent.WORK_PATH = Path(temp) / "work"
            result = agent._compile_and_run(
                {"language": "python", "source_code": "raise ValueError('runtime')\n", "stdin_data": ""},
                time_limit_ms=5000, memory_mb=128, output_limit=4096, compile_timeout_ms=5000,
            )
        self.assertEqual(result["compileStatus"], "SUCCESS")
        self.assertEqual(result["result"]["status"], "RUNTIME_ERROR")

    def test_javascript_syntax_error_is_reported_as_compile_error(self):
        from runner.agent import agent

        if shutil.which("node") is None:
            self.skipTest("Node.js is unavailable")
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            agent.WORK_PATH = root / "work"
            marker = root / "must-not-run.txt"
            invalid_source = (
                "require('node:fs').writeFileSync(" + repr(str(marker)) + ", 'executed');\n"
                "const value = ;\n"
            )
            result = agent._compile_and_run(
                {"language": "javascript", "source_code": invalid_source, "stdin_data": ""},
                time_limit_ms=1000, memory_mb=128, output_limit=4096, compile_timeout_ms=5000,
            )
            self.assertFalse(marker.exists(), "Node syntax validation must not execute learner source")
        self.assertEqual(result["compileStatus"], "COMPILE_ERROR")
        self.assertEqual(result["results"], [])

    def test_javascript_runtime_exception_remains_a_runtime_error(self):
        from runner.agent import agent

        if shutil.which("node") is None:
            self.skipTest("Node.js is unavailable")
        with tempfile.TemporaryDirectory() as temp:
            agent.WORK_PATH = Path(temp) / "work"
            result = agent._compile_and_run(
                {"language": "javascript", "source_code": "throw new Error('runtime');\n", "stdin_data": ""},
                time_limit_ms=5000, memory_mb=128, output_limit=4096, compile_timeout_ms=5000,
            )
        self.assertEqual(result["compileStatus"], "SUCCESS")
        self.assertEqual(result["result"]["status"], "RUNTIME_ERROR")

    def test_all_four_supported_toolchains_execute_a_single_case(self):
        from runner.agent import agent

        source = {
            "python": "print(input())",
            "java": "import java.util.*; public class Main { public static void main(String[] a) { Scanner s=new Scanner(System.in); System.out.println(s.nextLine()); } }",
            "cpp": r'''#include <iostream>
#include <string>
int main(){std::string s;std::getline(std::cin,s);std::cout<<s<<"\n";}''',
            "javascript": "const fs=require('fs'); console.log(fs.readFileSync(0,'utf8').trim());",
        }
        required = {"python": "python3", "java": "javac", "cpp": "g++", "javascript": "node"}
        missing = [lang for lang, binary in required.items() if shutil.which(binary) is None]
        if missing:
            self.skipTest("Toolchain unavailable: " + ", ".join(missing))
        with tempfile.TemporaryDirectory() as temp:
            agent.WORK_PATH = Path(temp) / "work"
            for language, code in source.items():
                with self.subTest(language=language):
                    result = agent._compile_and_run(
                        {"language": language, "source_code": code, "stdin_data": "codivara\n"},
                        time_limit_ms=3000, memory_mb=512, output_limit=4096, compile_timeout_ms=15_000,
                    )
                    self.assertEqual(result["compileStatus"], "SUCCESS", (language, result))
                    self.assertEqual(result["result"]["status"], "COMPLETED", (language, result))
                    self.assertEqual(result["result"]["stdout"], "codivara\n", (language, result))


if __name__ == "__main__":
    unittest.main()
