#!/usr/bin/env python3
"""Build and verify cumulative Codivara V85 checkpoint; never open environment files."""
from __future__ import annotations
import hashlib, json, os, zipfile
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT.parent / "Codivara-Session1-Checkpoint-2026-11-16-V85-PRODUCTION-ADMIN-EMAIL-POLICY.zip"
MANIFEST = ROOT / "docs" / "V85_CHECKPOINT_MANIFEST.json"
V84 = Path("/mnt/data/Codivara-Session1-Checkpoint-2026-11-16-V84-ACTUATOR-ACCESS-CONTROL.zip")
EXPECTED_CHANGED = {".github/workflows/ci.yml", "backend/src/main/java/com/backendatlas/config/ProductionSecurityGuard.java", "backend/src/test/java/com/backendatlas/config/ProductionSecurityGuardTest.java", "docs/RELEASE_GATE_MATRIX.md"}
EXPECTED_NEW = {"docs/SESSION_PROGRESS_V85.md", "docs/SESSION_HANDOFF_2026-11-16_V85.md", "scripts/validate_production_admin_email_contracts_v85.py", "scripts/build_codivara_v85_checkpoint.py"}
def forbidden(p: Path) -> bool:
    return any(x.lower() == ".env" or x.lower().startswith(".env.") for x in p.parts)
def excluded(p: Path) -> bool:
    parts={x.lower() for x in p.parts}
    return bool(parts & {".git","__pycache__",".pytest_cache",".mypy_cache","node_modules","target","dist","build",".ssh","secrets","credentials"}) or p.suffix.lower() in {".pyc",".pyo",".class",".pem",".key",".p12",".pfx",".crt",".cer"}
def names(path: Path) -> set[str]:
    with zipfile.ZipFile(path) as z: return {n for n in z.namelist() if not n.endswith("/") and not forbidden(Path(n))}
def sha(path: Path) -> str:
    h=hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""): h.update(chunk)
    return h.hexdigest()
def main() -> None:
    if not V84.is_file(): raise SystemExit(f"V84 baseline unavailable: {V84}")
    files=sorted((p for p in ROOT.rglob("*") if p.is_file() and p != MANIFEST and not forbidden(p.relative_to(ROOT)) and not excluded(p.relative_to(ROOT))),key=lambda p:p.relative_to(ROOT).as_posix())
    hashes={}; tree=hashlib.sha256()
    with zipfile.ZipFile(OUT,"w",zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for p in files:
            n=p.relative_to(ROOT).as_posix(); data=p.read_bytes(); digest=hashlib.sha256(data).hexdigest(); hashes[n]=digest; tree.update(n.encode()+b"\0"+bytes.fromhex(digest)); z.writestr(n,data)
    baseline=names(V84); current=names(OUT); missing=sorted(baseline-current)
    if missing: raise SystemExit(f"V84 paths missing: {missing[:20]}")
    changed=[]
    with zipfile.ZipFile(V84) as old:
        for n in sorted(baseline & current):
            if hashlib.sha256(old.read(n)).hexdigest()!=hashes[n]: changed.append(n)
    if set(changed)!=EXPECTED_CHANGED: raise SystemExit(f"Unexpected changed paths: {changed}")
    added=sorted(current-baseline)
    if set(added)!=EXPECTED_NEW: raise SystemExit(f"Unexpected new paths: {added}")
    manifest={"project":"Codivara","checkpoint":"V85 production administrator email policy","baseline":"V84 actuator access control","created_on":"2026-11-16","archive":OUT.name,"source_file_count_excluding_manifest":len(files),"file_count_including_manifest":len(current)+1,"source_tree_content_digest_before_manifest":tree.hexdigest(),"v84_baseline_path_count":len(baseline),"v84_missing_paths":missing,"v84_changed_existing_paths":changed,"new_paths_since_v84_excluding_manifest":added,"new_paths_since_v84_including_manifest":sorted(added+[MANIFEST.relative_to(ROOT).as_posix()]),"zip_crc_test":"PENDING_FINAL_CHECK","forbidden_env_entries":0,"environment_file_handling":"Excluded by filename/path only; never opened, read, printed, inspected or modified.","verification":"See docs/SESSION_PROGRESS_V85.md"}
    MANIFEST.write_text(json.dumps(manifest,indent=2)+"\n",encoding="utf-8")
    with zipfile.ZipFile(OUT,"a",zipfile.ZIP_DEFLATED,compresslevel=9) as z: z.write(MANIFEST,MANIFEST.relative_to(ROOT).as_posix())
    with zipfile.ZipFile(OUT) as z:
        bad=z.testzip(); listed=[n for n in z.namelist() if not n.endswith("/")]; env=[n for n in listed if forbidden(Path(n))]
    if bad or env or not baseline.issubset(set(listed)): raise SystemExit(f"Archive check failed: crc={bad}, env={len(env)}")
    manifest["zip_crc_test"]="PASS"; manifest["file_count_including_manifest"]=len(listed)
    MANIFEST.write_text(json.dumps(manifest,indent=2)+"\n",encoding="utf-8")
    temp=OUT.with_suffix(".tmp.zip")
    with zipfile.ZipFile(OUT) as src, zipfile.ZipFile(temp,"w",zipfile.ZIP_DEFLATED,compresslevel=9) as dst:
        for item in src.infolist(): dst.write(MANIFEST,item.filename) if item.filename==MANIFEST.relative_to(ROOT).as_posix() else dst.writestr(item,src.read(item.filename))
    os.replace(temp,OUT)
    with zipfile.ZipFile(OUT) as z:
        bad=z.testzip(); listed=[n for n in z.namelist() if not n.endswith("/")]; env=[n for n in listed if forbidden(Path(n))]
    if bad or env or not baseline.issubset(set(listed)) or len(listed)!=manifest["file_count_including_manifest"]: raise SystemExit("Final checkpoint verification failed")
    print(f"Created {OUT}\nFiles: {len(listed)} | Bytes: {OUT.stat().st_size} | SHA-256: {sha(OUT)}")
    print(f"V84 baseline: {len(baseline)} | missing: {len(baseline-set(listed))} | changed: {len(changed)} | new incl. manifest: {len(added)+1}")
    print(f"ZIP CRC: PASS | .env/.env.* entries: {len(env)}")
if __name__=="__main__": main()
