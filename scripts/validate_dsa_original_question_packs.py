#!/usr/bin/env python3
"""Validate original Codivara DSA question packs and optionally execute all language solutions."""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACK_DIR = ROOT / "content/dsa/question-bank"
LANGUAGES = {"java", "python", "cpp", "javascript"}
REQUIRED = ("id", "slug", "title", "topic", "difficulty", "statement", "input",
            "output", "constraints", "examples", "hints", "editorial", "complexity",
            "starterCode", "referenceSolutions", "tests", "tags")


def validate_pack(path: Path, execute: bool) -> tuple[int, int]:
    pack = json.loads(path.read_text(encoding="utf-8"))
    assert pack.get("schemaVersion") == "codivara.dsa-question-pack.v1", f"{path}: unsupported schema"
    assert pack.get("contentStatus") == "DRAFT", f"{path}: content must remain DRAFT"
    assert pack.get("publicationStatus") == "NOT_PUBLISHED", f"{path}: publication must remain disabled"
    assert pack.get("rights", {}).get("status") == "USER_OWNED", f"{path}: original content rights missing"
    assert pack.get("count", {}).get("acceptedProblems") == 0, f"{path}: draft cannot be counted as accepted"
    problems = pack.get("problems")
    assert isinstance(problems, list) and problems, f"{path}: empty problem list"
    ids, slugs = set(), set()
    executed = 0
    for problem in problems:
        missing = [key for key in REQUIRED if key not in problem]
        assert not missing, f"{path}: {problem.get('id')} missing {missing}"
        assert problem["id"] not in ids and problem["slug"] not in slugs, f"{path}: duplicate id/slug"
        ids.add(problem["id"]); slugs.add(problem["slug"])
        assert problem["topic"] and problem["difficulty"] in {"EASY", "MEDIUM", "HARD"}
        assert len(problem["statement"]) >= 80 and len(problem["constraints"]) >= 1
        assert len(problem["examples"]) >= 2 and len(problem["hints"]) >= 1
        assert len(problem["editorial"]) >= 100 and len(problem["tests"]) >= 3
        assert set(problem["starterCode"]) == LANGUAGES
        assert set(problem["referenceSolutions"]) == LANGUAGES
        assert all(problem["referenceSolutions"][lang].strip() for lang in LANGUAGES)
        assert all(test["kind"] in {"PUBLIC", "HIDDEN"} and "input" in test and "output" in test for test in problem["tests"])
        if execute:
            for language in sorted(LANGUAGES):
                run_solution(problem, language)
                executed += len(problem["tests"])
    assert pack.get("count", {}).get("draftProblems") == len(problems), f"{path}: draft count mismatch"
    return len(problems), executed


def run_solution(problem: dict, language: str) -> None:
    source = problem["referenceSolutions"][language]
    with tempfile.TemporaryDirectory(prefix="codivara-dsa-pack-") as temp:
        work = Path(temp)
        if language == "python":
            command = [sys.executable, "-I", str(write(work / "main.py", source))]
        elif language == "javascript":
            command = ["node", str(write(work / "main.js", source))]
        elif language == "cpp":
            source_path = write(work / "main.cpp", source)
            binary = work / "solution"
            subprocess.run(["g++", "-std=c++20", "-O2", "-pipe", str(source_path), "-o", str(binary)],
                           check=True, capture_output=True, text=True, timeout=30)
            command = [str(binary)]
        else:
            source_path = write(work / "Main.java", source)
            subprocess.run(["javac", str(source_path)], check=True, capture_output=True, text=True, timeout=30)
            command = ["java", "-cp", str(work), "Main"]
        for index, case in enumerate(problem["tests"], 1):
            result = subprocess.run(command, input=case["input"], capture_output=True, text=True,
                                    timeout=3, cwd=work)
            assert result.returncode == 0, (
                f'{problem["id"]}/{language}/test-{index}: exit {result.returncode}: {result.stderr[:500]}'
            )
            actual = result.stdout.strip()
            expected = case["output"].strip()
            assert actual == expected, (
                f'{problem["id"]}/{language}/test-{index}: expected {expected!r}, got {actual!r}'
            )


def write(path: Path, content: str) -> Path:
    path.write_text(content, encoding="utf-8")
    return path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--execute", action="store_true",
                        help="compile/run all four reference solutions against every test case")
    args = parser.parse_args()
    files = sorted(PACK_DIR.glob("*.json"))
    if not files:
        print("No DSA question packs found.", file=sys.stderr)
        return 1
    total, executed = 0, 0
    for path in files:
        count, cases = validate_pack(path, args.execute)
        total += count; executed += cases
        print(f"PASS {path.relative_to(ROOT)}: {count} draft problems")
    print(f"Question-pack validation: {total} draft problems; {executed} language test executions")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
