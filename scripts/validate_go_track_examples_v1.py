#!/usr/bin/env python3
"""Validate Go example/evidence consistency without executing learner code.

Local execution results are recorded as LOCAL_ONLY. This validator does not
claim trusted-runner, Go 1.27, or security-sandbox verification.
"""
from __future__ import annotations
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT / "content/go-track-execution-evidence-v1.json"


def fail(message: str) -> None:
    raise SystemExit(f"FAIL: {message}")


def main() -> None:
    data = json.loads(EVIDENCE.read_text(encoding="utf-8"))
    if data.get("status") != "LOCAL_EXECUTION_EVIDENCE_ONLY" or data.get("publicationEligible") is not False:
        fail("Go evidence must remain explicitly local-only and publication-ineligible")
    if data.get("toolchain") != "go1.23.2 linux/amd64":
        fail("unexpected local Go toolchain")
    results = data.get("results", {})
    if len(results) != 12:
        fail(f"expected 12 Go topic evidence records, found {len(results)}")
    checked = 0
    for slug, result in results.items():
        if result.get("executionStatus") != "PASSED_LOCAL_ONLY":
            fail(f"local Go execution did not pass: {slug}")
        if result.get("evidenceOrigin") != "LOCAL_EXECUTION_NOT_TRUSTED_RUNNER":
            fail(f"incorrect evidence provenance: {slug}")
        if result.get("toolchainVersion") != "go1.23.2":
            fail(f"toolchain version mismatch: {slug}")
        folder = ROOT / "content/examples/go" / slug
        ref = ROOT / "content/library/go" / slug / "reference.md"
        if not ref.is_file():
            fail(f"reference record missing: {slug}")
        text = ref.read_text(encoding="utf-8")
        if "Status: DRAFT" not in text or "PENDING_TRUSTED_RUNNER_GO_1_27" not in text:
            fail(f"publication or trusted-runner gate missing: {slug}")
        for relative, expected in result.get("files", {}).items():
            path = folder / relative
            if not path.is_file():
                fail(f"source file missing: {path.relative_to(ROOT)}")
            raw = path.read_bytes()
            if hashlib.sha256(raw).hexdigest() != expected:
                fail(f"source hash mismatch: {path.relative_to(ROOT)}")
            source = raw.decode("utf-8").rstrip()
            if path.suffix == ".go" and source not in text:
                fail(f"reference does not contain exact runnable source: {slug}/{relative}")
        if not result.get("stdout") or result.get("exitCode") != 0:
            fail(f"local run evidence incomplete: {slug}")
        checked += 1
    print(f"PASS Go reference/source consistency: {checked}/12 topics")
    print("PASS exact source hashes and local run records: 12/12")
    print("PASS all records remain DRAFT; Go 1.27 trusted-runner gate remains open")
    print("NOTE: this is evidence consistency only; it does not rerun code or prove sandbox isolation.")


if __name__ == "__main__":
    main()
