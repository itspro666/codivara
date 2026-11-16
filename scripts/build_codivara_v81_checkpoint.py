#!/usr/bin/env python3
"""Build and verify cumulative Codivara V81 checkpoint without opening env files."""
from __future__ import annotations
import hashlib, json, os, zipfile
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT.parent / 'Codivara-Session1-Checkpoint-2026-11-16-V81-REGISTRATION-CONFLICTS.zip'
MANIFEST = ROOT / 'docs' / 'V81_CHECKPOINT_MANIFEST.json'
V80 = Path('/mnt/data/Codivara-Session1-Checkpoint-2026-11-16-V80-API-SECURITY-HEADERS.zip')
EXPECTED_CHANGED = {
    '.github/workflows/ci.yml',
    'backend/src/main/java/com/backendatlas/auth/AuthService.java',
    'backend/src/main/java/com/backendatlas/common/ApiExceptionHandler.java',
    'backend/src/test/java/com/backendatlas/auth/AuthServiceTest.java',
    'backend/src/test/java/com/backendatlas/common/ApiExceptionHandlerStatusTest.java',
    'docs/RELEASE_GATE_MATRIX.md',
}
EXPECTED_NEW = {
    'docs/SESSION_PROGRESS_V81.md',
    'docs/SESSION_HANDOFF_2026-11-16_V81.md',
    'scripts/validate_auth_conflict_contracts_v81.py',
    'scripts/build_codivara_v81_checkpoint.py',
}
def forbidden(relative: Path) -> bool:
    return any(part.lower() == '.env' or part.lower().startswith('.env.') for part in relative.parts)
def excluded(relative: Path) -> bool:
    parts = {p.lower() for p in relative.parts}
    return bool(parts & {'.git','__pycache__','.pytest_cache','.mypy_cache','node_modules','target','dist','build','.ssh','secrets','credentials'}) or relative.suffix.lower() in {'.pyc','.pyo','.class','.pem','.key','.p12','.pfx','.crt','.cer'}
def names(path: Path) -> set[str]:
    with zipfile.ZipFile(path) as z: return {n for n in z.namelist() if not n.endswith('/') and not forbidden(Path(n))}
def sha(path: Path) -> str:
    h=hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''): h.update(chunk)
    return h.hexdigest()
def main() -> None:
    if not V80.is_file(): raise SystemExit(f'V80 baseline unavailable: {V80}')
    paths=[]
    for p in ROOT.rglob('*'):
        rel=p.relative_to(ROOT)
        if forbidden(rel) or excluded(rel) or not p.is_file() or p==MANIFEST: continue
        paths.append(p)
    paths.sort(key=lambda p:p.relative_to(ROOT).as_posix())
    hashes={}; tree=hashlib.sha256()
    with zipfile.ZipFile(OUT,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for p in paths:
            rel=p.relative_to(ROOT).as_posix(); data=p.read_bytes(); digest=hashlib.sha256(data).hexdigest()
            hashes[rel]=digest; tree.update(rel.encode()+b'\0'+bytes.fromhex(digest)); z.writestr(rel,data)
    baseline=names(V80); current=names(OUT); missing=sorted(baseline-current)
    if missing: raise SystemExit(f'V80 paths missing: {missing[:20]}')
    changed=[]
    with zipfile.ZipFile(V80) as old:
        for n in sorted(baseline & current):
            if hashlib.sha256(old.read(n)).hexdigest()!=hashes[n]: changed.append(n)
    if set(changed)!=EXPECTED_CHANGED: raise SystemExit(f'Unexpected changed paths: {changed}')
    added=sorted(current-baseline)
    if set(added)!=EXPECTED_NEW: raise SystemExit(f'Unexpected new paths: {added}')
    manifest={'project':'Codivara','checkpoint':'V81 registration conflict correctness','baseline':'V80 API security response-header hardening','created_on':'2026-11-16','archive':OUT.name,'source_file_count_excluding_manifest':len(paths),'file_count_including_manifest':len(current)+1,'source_tree_content_digest_before_manifest':tree.hexdigest(),'v80_baseline_path_count':len(baseline),'v80_missing_paths':missing,'v80_changed_existing_paths':changed,'new_paths_since_v80_excluding_manifest':added,'new_paths_since_v80_including_manifest':sorted(added+[MANIFEST.relative_to(ROOT).as_posix()]),'zip_crc_test':'PENDING_FINAL_CHECK','forbidden_env_entries':0,'environment_file_handling':'Excluded by filename/path only; never opened, read, printed, inspected or modified.','verification':'See docs/SESSION_PROGRESS_V81.md'}
    MANIFEST.write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
    with zipfile.ZipFile(OUT,'a',zipfile.ZIP_DEFLATED,compresslevel=9) as z: z.write(MANIFEST,MANIFEST.relative_to(ROOT).as_posix())
    with zipfile.ZipFile(OUT) as z:
        bad=z.testzip(); final=[n for n in z.namelist() if not n.endswith('/')]; env=[n for n in final if forbidden(Path(n))]
    if bad or env or not baseline.issubset(set(final)): raise SystemExit(f'Archive check failed: crc={bad}, env={len(env)}')
    manifest['zip_crc_test']='PASS'; manifest['file_count_including_manifest']=len(final)
    MANIFEST.write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
    temp=OUT.with_suffix('.tmp.zip')
    with zipfile.ZipFile(OUT) as src, zipfile.ZipFile(temp,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as dst:
        for item in src.infolist(): dst.write(MANIFEST,item.filename) if item.filename==MANIFEST.relative_to(ROOT).as_posix() else dst.writestr(item,src.read(item.filename))
    os.replace(temp,OUT)
    with zipfile.ZipFile(OUT) as z:
        bad=z.testzip(); final=[n for n in z.namelist() if not n.endswith('/')]; env=[n for n in final if forbidden(Path(n))]
    if bad or env or not baseline.issubset(set(final)) or len(final)!=manifest['file_count_including_manifest']: raise SystemExit('Final checkpoint verification failed')
    print(f'Created {OUT}')
    print(f'Files: {len(final)} | Bytes: {OUT.stat().st_size} | SHA-256: {sha(OUT)}')
    print(f'V80 baseline: {len(baseline)} | missing: {len(baseline-set(final))} | changed: {len(changed)} | new incl. manifest: {len(added)+1}')
    print(f'ZIP CRC: PASS | .env/.env.* entries: {len(env)}')
if __name__=='__main__': main()
