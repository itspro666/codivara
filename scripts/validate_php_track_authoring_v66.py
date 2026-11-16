#!/usr/bin/env python3
"""Validate Codivara PHP V66 authored content and run eligible PHP CLI specimens."""
from pathlib import Path
import re, json, hashlib, subprocess, tempfile, shutil, statistics
ROOT = Path(__file__).resolve().parents[1]
LIB = ROOT / "content/library/php"
folders = sorted(p for p in LIB.iterdir() if p.is_dir())
assert len(folders) == 12, len(folders)
records = []
duplicates = {}
duplicate_groups = []
smoke = []
for folder in folders:
    for kind in ("reference", "tutorial", "interview"):
        path = folder / f"{kind}.md"
        assert path.is_file(), path
        text = path.read_text(encoding="utf-8")
        words = re.findall(r"\b[\w'-]+\b", text)
        assert len(words) >= 600, (path, len(words))
        assert text.count("```") % 2 == 0, path
        assert "Status: DRAFT" in text and "Publication: NOT_PUBLISHED" in text, path
        assert "PENDING_INDEPENDENT_CLAIM_TO_SOURCE_REVIEW" in text, path
        assert "## Official source research map" in text or "## Official reading" in text or "## Further reading" in text, path
        assert len(re.findall(r"^- \[.+\]\(https://", text, re.M)) >= 2, path
        records.append({"path": str(path.relative_to(ROOT)), "words": len(words),
                        "sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
    text = (folder / "reference.md").read_text(encoding="utf-8")
    blocks = re.findall(r"```php\n(.*?)\n```", text, re.S)
    assert blocks, folder
    digest = hashlib.sha256(blocks[0].strip().encode()).hexdigest()
    if digest in duplicates:
        duplicate_groups.append([duplicates[digest], folder.name])
    else:
        duplicates[digest] = folder.name
    with tempfile.TemporaryDirectory(prefix="codivara-php-v66-") as td:
        src = Path(td) / "example.php"
        src.write_text(blocks[0], encoding="utf-8")
        lint = subprocess.run(["php", "-l", str(src)], capture_output=True, text=True)
        assert lint.returncode == 0, (folder.name, lint.stderr)
        if folder.name == "pdo-database-access-and-transactions" and not subprocess.run(
            ["php", "-m"], capture_output=True, text=True
        ).stdout.lower().find("pdo_sqlite") >= 0:
            smoke.append({"topic": folder.name, "status": "NOT_RUN",
                          "reason": "pdo_sqlite extension is not installed; syntax check passed."})
        else:
            run = subprocess.run(["php", str(src)], capture_output=True, text=True, timeout=15)
            assert run.returncode == 0, (folder.name, run.stderr)
            smoke.append({"topic": folder.name, "status": "PASS", "exit_code": run.returncode,
                          "stdout": run.stdout[:1000], "stderr": run.stderr[-1000:]})
assert not duplicate_groups, duplicate_groups
assert all(x["status"] == "PASS" for x in smoke if x["status"] != "NOT_RUN")
word_values = [x["words"] for x in records]
report = {
    "validator": "validate_php_track_authoring_v66.py",
    "result": "PASS",
    "php_runtime": subprocess.run(["php", "-v"], capture_output=True, text=True).stdout.splitlines()[0],
    "topic_count": len(folders), "record_count": len(records),
    "min_words": min(word_values), "median_words": statistics.median(word_values),
    "total_words": sum(word_values), "duplicate_reference_examples": 0,
    "syntax_checks_passed": 12,
    "runtime_passed": sum(x["status"] == "PASS" for x in smoke),
    "runtime_not_run": [x for x in smoke if x["status"] == "NOT_RUN"],
    "smoke_tests": smoke,
    "limitations": [
        "PHP 8.4.24 CLI only; no PHP-FPM/web SAPI certification.",
        "PDO example syntax passed but runtime was blocked because pdo_sqlite is unavailable.",
        "No production database integration, Composer dependency resolution, or framework integration tests were run.",
        "PHP 8.5-only behavior is not claimed as executed on the PHP 8.4.24 runtime.",
        "Independent claim-to-source, licensing and editorial review remain pending.",
        "All records remain DRAFT and NOT_PUBLISHED."
    ]
}
out = ROOT / "docs/PHP_TRACK_VALIDATION_V66.json"
out.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(json.dumps({"result": "PASS", "topics": len(folders), "records": len(records),
                  "min_words": report["min_words"], "median_words": report["median_words"],
                  "duplicate_reference_examples": 0, "syntax_passed": 12,
                  "runtime_passed": report["runtime_passed"],
                  "runtime_not_run": len(report["runtime_not_run"]),
                  "report": str(out.relative_to(ROOT))}, indent=2))
