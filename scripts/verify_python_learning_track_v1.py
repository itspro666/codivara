#!/usr/bin/env python3
"""Run the Python track's exact Markdown examples in a clean local subprocess.

The resulting evidence is explicitly LOCAL_ONLY and cannot satisfy Codivara's
TRUSTED_RUNNER publication requirement. No environment files are read.
"""
from __future__ import annotations
import argparse
import hashlib
import importlib.util
import json
import os
import platform
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BUILDER_PATH = ROOT / "scripts/build_python_learning_track_v1.py"
EVIDENCE_PATH = ROOT / "content/python-track-execution-evidence-v1.json"


def load_builder():
    spec = importlib.util.spec_from_file_location("python_track_builder", BUILDER_PATH)
    if spec is None or spec.loader is None:
        raise SystemExit("Could not load the Python track builder")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def run_samples(capture: bool) -> dict:
    builder = load_builder()
    version = sys.version.split()[0]
    if sys.implementation.name != "cpython" or version != "3.13.5":
        raise SystemExit(f"Expected CPython 3.13.5, found {sys.implementation.name} {version}")

    results = {}
    failures = []
    for item in builder.TRACK:
        source = item["example"]
        with tempfile.TemporaryDirectory(prefix="codivara-python-content-") as directory:
            command = [sys.executable, "-I", "-S", "-c", source]
            env = {"PATH": os.environ.get("PATH", "")}
            try:
                completed = subprocess.run(
                    command,
                    cwd=directory,
                    env=env,
                    text=True,
                    capture_output=True,
                    timeout=8,
                    check=False,
                )
                stdout = completed.stdout
                stderr = completed.stderr
                code = completed.returncode
            except subprocess.TimeoutExpired as exc:
                stdout = exc.stdout or ""
                stderr = (exc.stderr or "") + "\nTIMEOUT: execution exceeded 8 seconds"
                code = 124

        result = {
            "toolchain": "CPython",
            "toolchainVersion": version,
            "implementation": sys.implementation.name,
            "platform": platform.platform(),
            "command": command,
            "sourceCode": source,
            "workingDirectoryPolicy": "fresh temporary directory",
            "pythonFlags": ["-I", "-S"],
            "executionScope": "local curated sample subprocess; not an operating-system security sandbox",
            "networkRestricted": False,
            "codeSha256": sha256(source.encode("utf-8")),
            "stdout": stdout,
            "stderr": stderr,
            "stdoutSha256": sha256(stdout.encode("utf-8")),
            "stderrSha256": sha256(stderr.encode("utf-8")),
            "exitCode": code,
            "executionStatus": "PASSED_LOCAL_ONLY" if code == 0 and not stderr else "FAILED",
            "evidenceOrigin": "LOCAL_SUBPROCESS_NOT_TRUSTED_RUNNER",
            "executedOn": "2026-11-15",
        }
        results[item["slug"]] = result
        print(f"{'PASS' if result['executionStatus'] == 'PASSED_LOCAL_ONLY' else 'FAIL'} {item['slug']} exit={code} stdout={stdout.strip()!r}")
        if result["executionStatus"] != "PASSED_LOCAL_ONLY":
            failures.append(item["slug"])

    if capture:
        payload = {
            "schemaVersion": 1,
            "scope": "Python curriculum track content examples only",
            "status": "LOCAL_EXECUTION_EVIDENCE_ONLY",
            "publicationEligible": False,
            "reason": "Codivara publication requires matching TRUSTED_RUNNER evidence; local subprocess checks are not trusted-runner evidence.",
            "results": results,
        }
        EVIDENCE_PATH.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"Evidence written: {EVIDENCE_PATH.relative_to(ROOT)}")

    print(f"Summary: {len(results) - len(failures)}/{len(results)} local sample runs passed; trusted-runner gate remains outstanding.")
    if failures:
        raise SystemExit("Failed sample runs: " + ", ".join(failures))
    return results


def verify_files_and_migration() -> None:
    builder = load_builder()
    if not EVIDENCE_PATH.exists():
        raise SystemExit("Execution evidence missing; run with --capture first")
    evidence = json.loads(EVIDENCE_PATH.read_text(encoding="utf-8"))
    if evidence.get("status") != "LOCAL_EXECUTION_EVIDENCE_ONLY" or evidence.get("publicationEligible") is not False:
        raise SystemExit("Local evidence provenance was not preserved")
    results = evidence.get("results", {})
    if len(results) != 12:
        raise SystemExit(f"Expected 12 sample evidence records, found {len(results)}")

    for item in builder.TRACK:
        folder = ROOT / "content/library/python" / item["slug"]
        expected_files = {
            "reference.md": builder.make_reference(item),
            "tutorial.md": builder.make_tutorial(item),
            "interview.md": builder.make_interview(item),
        }
        for name, expected in expected_files.items():
            actual = (folder / name).read_text(encoding="utf-8")
            if actual != expected:
                raise SystemExit(f"Generated content differs from builder: {folder / name}")
            if "Status: DRAFT" not in actual:
                raise SystemExit(f"Non-DRAFT content found: {folder / name}")
        result = results[item["slug"]]
        if result["executionStatus"] != "PASSED_LOCAL_ONLY":
            raise SystemExit(f"Local sample did not pass: {item['slug']}")
        if result.get("sourceCode") != item["example"] or result.get("codeSha256") != sha256(item["example"].encode("utf-8")):
            raise SystemExit(f"Execution evidence does not match exact sample source: {item['slug']}")
        if result.get("command", [])[-1:] != [item["example"]] or result.get("pythonFlags") != ["-I", "-S"]:
            raise SystemExit(f"Execution command metadata is inconsistent: {item['slug']}")

    migration = ROOT / "backend/src/main/resources/db/migration/V37__deepen_python_learning_track.sql"
    sql = migration.read_text(encoding="utf-8")
    # Lexical quote/parenthesis check. It is deliberately not presented as a MySQL execution.
    single = double = backtick = False
    parens = 0
    statements = 0
    i = 0
    while i < len(sql):
        ch = sql[i]
        nxt = sql[i + 1] if i + 1 < len(sql) else ""
        if not (single or double or backtick):
            if ch == "-" and nxt == "-":
                end = sql.find("\n", i)
                i = len(sql) if end < 0 else end + 1
                continue
            if ch == "/" and nxt == "*":
                end = sql.find("*/", i + 2)
                if end < 0:
                    raise SystemExit("V37 has an unterminated SQL block comment")
                i = end + 2
                continue
            if ch == "'": single = True
            elif ch == '"': double = True
            elif ch == "`": backtick = True
            elif ch == "(": parens += 1
            elif ch == ")":
                parens -= 1
                if parens < 0:
                    raise SystemExit("V37 has unbalanced closing parentheses")
            elif ch == ";": statements += 1
        else:
            if single and ch == "'":
                if nxt == "'": i += 1
                else: single = False
            elif double and ch == '"':
                if nxt == '"': i += 1
                else: double = False
            elif backtick and ch == "`":
                if nxt == "`": i += 1
                else: backtick = False
            elif ch == "\\" and (single or double):
                i += 1
        i += 1
    if single or double or backtick or parens != 0:
        raise SystemExit("V37 SQL lexical validation failed")
    if statements < 100:
        raise SystemExit(f"V37 unexpectedly short: only {statements} SQL statements")
    if "'PUBLISHED'" in sql or "review_status='VERIFIED'" in sql or "status='PUBLISHED'" in sql:
        raise SystemExit("V37 must not promote or publish content")
    if "INTERVIEW_QUESTION" in sql:
        raise SystemExit("V37 source metadata must use the existing INTERVIEW source type")
    if "status='DRAFT'" not in sql or "review_status='DRAFT'" not in sql:
        raise SystemExit("V37 is missing draft-only guards")
    print(f"PASS generated files: 36 exact-match records; V37 lexical scan: {statements} statements")
    print("PASS publication policy: all records remain DRAFT; no trusted-runner evidence is claimed")
    print("NOTE: MySQL/Flyway execution is not performed by this verifier.")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--capture", action="store_true", help="run exact samples and write local-only evidence")
    parser.add_argument("--verify", action="store_true", help="verify generated files and migration after build")
    args = parser.parse_args()
    if args.capture:
        run_samples(capture=True)
    if args.verify:
        verify_files_and_migration()
    if not args.capture and not args.verify:
        parser.error("choose --capture and/or --verify")


if __name__ == "__main__":
    main()
