#!/usr/bin/env python3
"""Build and verify cumulative Codivara V86 checkpoint; never open environment files."""
from __future__ import annotations
import hashlib, json, os, zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT.parent/"Codivara-Session1-Checkpoint-2026-11-16-V86-STATELESS-CORS-CREDENTIALS.zip"
MANIFEST=ROOT/"docs"/"V86_CHECKPOINT_MANIFEST.json"
V85=Path("/mnt/data/Codivara-Session1-Checkpoint-2026-11-16-V85-PRODUCTION-ADMIN-EMAIL-POLICY.zip")
EXPECTED_CHANGED={".github/workflows/ci.yml","backend/src/main/java/com/backendatlas/config/SecurityConfig.java","docs/RELEASE_GATE_MATRIX.md"}
EXPECTED_NEW={"docs/SESSION_PROGRESS_V86.md","docs/SESSION_HANDOFF_2026-11-16_V86.md","scripts/validate_cors_credentials_contracts_v86.py","scripts/build_codivara_v86_checkpoint.py"}
def forbidden(p:Path)->bool:return any(x.lower()==".env" or x.lower().startswith(".env.") for x in p.parts)
def excluded(p:Path)->bool:
 parts={x.lower() for x in p.parts}
 return bool(parts&{".git","__pycache__",".pytest_cache",".mypy_cache","node_modules","target","dist","build",".ssh","secrets","credentials"}) or p.suffix.lower() in {".pyc",".pyo",".class",".pem",".key",".p12",".pfx",".crt",".cer"}
def names(p:Path)->set[str]:
 with zipfile.ZipFile(p) as z:return {n for n in z.namelist() if not n.endswith("/") and not forbidden(Path(n))}
def sha(p:Path)->str:
 h=hashlib.sha256()
 with p.open("rb") as f:
  for b in iter(lambda:f.read(1024*1024),b""):h.update(b)
 return h.hexdigest()
def main()->None:
 if not V85.is_file():raise SystemExit(f"V85 baseline unavailable: {V85}")
 files=sorted((p for p in ROOT.rglob("*") if p.is_file() and p!=MANIFEST and not forbidden(p.relative_to(ROOT)) and not excluded(p.relative_to(ROOT))),key=lambda p:p.relative_to(ROOT).as_posix())
 hashes={};tree=hashlib.sha256()
 with zipfile.ZipFile(OUT,"w",zipfile.ZIP_DEFLATED,compresslevel=9) as z:
  for p in files:
   n=p.relative_to(ROOT).as_posix();data=p.read_bytes();d=hashlib.sha256(data).hexdigest();hashes[n]=d;tree.update(n.encode()+b"\0"+bytes.fromhex(d));z.writestr(n,data)
 baseline=names(V85);current=names(OUT);missing=sorted(baseline-current)
 if missing:raise SystemExit(f"V85 paths missing: {missing[:20]}")
 changed=[]
 with zipfile.ZipFile(V85) as old:
  for n in sorted(baseline&current):
   if hashlib.sha256(old.read(n)).hexdigest()!=hashes[n]:changed.append(n)
 if set(changed)!=EXPECTED_CHANGED:raise SystemExit(f"Unexpected changed paths: {changed}")
 added=sorted(current-baseline)
 if set(added)!=EXPECTED_NEW:raise SystemExit(f"Unexpected new paths: {added}")
 m={"project":"Codivara","checkpoint":"V86 stateless API CORS credentials","baseline":"V85 production administrator email policy","created_on":"2026-11-16","archive":OUT.name,"source_file_count_excluding_manifest":len(files),"file_count_including_manifest":len(current)+1,"source_tree_content_digest_before_manifest":tree.hexdigest(),"v85_baseline_path_count":len(baseline),"v85_missing_paths":missing,"v85_changed_existing_paths":changed,"new_paths_since_v85_excluding_manifest":added,"new_paths_since_v85_including_manifest":sorted(added+[MANIFEST.relative_to(ROOT).as_posix()]),"zip_crc_test":"PENDING_FINAL_CHECK","forbidden_env_entries":0,"environment_file_handling":"Excluded by filename/path only; never opened, read, printed, inspected or modified.","verification":"See docs/SESSION_PROGRESS_V86.md"}
 MANIFEST.write_text(json.dumps(m,indent=2)+"\n",encoding="utf-8")
 with zipfile.ZipFile(OUT,"a",zipfile.ZIP_DEFLATED,compresslevel=9) as z:z.write(MANIFEST,MANIFEST.relative_to(ROOT).as_posix())
 with zipfile.ZipFile(OUT) as z:
  bad=z.testzip();listed=[n for n in z.namelist() if not n.endswith("/")];env=[n for n in listed if forbidden(Path(n))]
 if bad or env or not baseline.issubset(set(listed)):raise SystemExit(f"Archive check failed: crc={bad}, env={len(env)}")
 m["zip_crc_test"]="PASS";m["file_count_including_manifest"]=len(listed);MANIFEST.write_text(json.dumps(m,indent=2)+"\n",encoding="utf-8")
 tmp=OUT.with_suffix(".tmp.zip")
 with zipfile.ZipFile(OUT) as src,zipfile.ZipFile(tmp,"w",zipfile.ZIP_DEFLATED,compresslevel=9) as dst:
  for item in src.infolist():dst.write(MANIFEST,item.filename) if item.filename==MANIFEST.relative_to(ROOT).as_posix() else dst.writestr(item,src.read(item.filename))
 os.replace(tmp,OUT)
 with zipfile.ZipFile(OUT) as z:
  bad=z.testzip();listed=[n for n in z.namelist() if not n.endswith("/")];env=[n for n in listed if forbidden(Path(n))]
 if bad or env or not baseline.issubset(set(listed)) or len(listed)!=m["file_count_including_manifest"]:raise SystemExit("Final checkpoint verification failed")
 print(f"Created {OUT}\nFiles: {len(listed)} | Bytes: {OUT.stat().st_size} | SHA-256: {sha(OUT)}")
 print(f"V85 baseline: {len(baseline)} | missing: {len(baseline-set(listed))} | changed: {len(changed)} | new incl. manifest: {len(added)+1}")
 print(f"ZIP CRC: PASS | .env/.env.* entries: {len(env)}")
if __name__=="__main__":main()
