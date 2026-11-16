#!/usr/bin/env python3
"""Run JavaScript learning examples locally with Node; never claims trusted-runner.

Eleven examples exercise Node's local V22.16.0 runtime. The browser API example
uses only a Node EventTarget mock and is labelled MOCKED_DOM_ONLY. It is not a
browser integration test. No environment files are read.
"""
from __future__ import annotations
import hashlib, json, shutil, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "content/examples/javascript"
LIB = ROOT / "content/library/javascript"
OUT = ROOT / "content/javascript-track-execution-evidence-v1.json"
BROWSER_SLUG = "browser-apis-and-dom-host-environment"

def fail(message: str) -> None:
    raise SystemExit(f"FAIL: {message}")

def main() -> None:
    node = shutil.which("node")
    if not node:
        fail("Node.js executable is unavailable")
    version = subprocess.run([node, "--version"], capture_output=True, text=True, timeout=5, check=True).stdout.strip()
    if not version.startswith("v22."):
        fail(f"expected Node.js 22.x for this evidence record, found {version}")

    results = {}
    for folder in sorted(p for p in EXAMPLES.iterdir() if p.is_dir()):
        slug = folder.name
        sample = folder / "index.mjs"
        if not sample.is_file():
            fail(f"missing example file: {sample.relative_to(ROOT)}")
        raw = sample.read_bytes()
        digest = hashlib.sha256(raw.rstrip(b"\n")).hexdigest()
        code_text = raw.decode("utf-8").rstrip("\n")
        record = (LIB / slug / "reference.md").read_text(encoding="utf-8")
        import re
        match = re.search(r"Code SHA-256: `([0-9a-f]{64})`", record)
        if not match or match.group(1) != digest:
            fail(f"code hash mismatch between Markdown and standalone example: {slug}")
        check = subprocess.run([node, "--check", str(sample)], cwd=ROOT, capture_output=True, text=True, timeout=10)
        if check.returncode != 0:
            fail(f"Node syntax check failed for {slug}: {check.stderr}")
        run = subprocess.run([node, str(sample)], cwd=ROOT, capture_output=True, text=True, timeout=10)
        if run.returncode != 0:
            fail(f"Node execution failed for {slug}: {run.stderr}")
        status = "PASSED_LOCAL_MOCKED_DOM_ONLY" if slug == BROWSER_SLUG else "PASSED_LOCAL_NODE_ONLY"
        results[slug] = {
            "executionStatus": status,
            "evidenceOrigin": "LOCAL_NODE_22_16_0_NOT_CODIVARA_TRUSTED_RUNNER",
            "sha256": digest,
            "command": f"node content/examples/javascript/{slug}/index.mjs",
            "exitCode": run.returncode,
            "stdout": run.stdout.rstrip("\n"),
            "stderr": run.stderr,
            "syntaxCheck": "PASSED",
        }

    if len(results) != 12:
        fail(f"expected 12 JavaScript examples, found {len(results)}")
    payload = {
        "revision": "javascript-track-execution-evidence-v1",
        "status": "LOCAL_EXECUTION_EVIDENCE_ONLY",
        "toolchain": f"Node.js {version} linux/amd64",
        "totalExamples": 12,
        "passedLocalNode": 11,
        "passedLocalMockedDomOnly": 1,
        "trustedRunnerExecution": "PENDING_FOR_ALL_CODE_BEARING_RECORDS",
        "browserIntegration": "PENDING_REAL_BROWSER_TESTS",
        "publicationEligible": False,
        "results": results,
        "limitations": [
            "Local execution is not Codivara trusted-runner evidence.",
            "The DOM example ran only against a Node EventTarget mock; no real browser DOM or browser automation was exercised.",
            "These samples do not prove the rest of the JavaScript track or other language tracks are executable.",
            "Independent editorial review remains pending and no content is published."
        ]
    }
    OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"PASS JavaScript local examples: {len(results)}/12 on {version}")
    print("PASS syntax checks: 12/12")
    print("PASS local Node execution: 11/11; mocked DOM contract: 1/1")
    print("OPEN: Codivara trusted runner, real browser integration and independent editorial approval")

if __name__ == "__main__":
    main()
