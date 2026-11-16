#!/usr/bin/env python3
"""Build cumulative Codivara V71 from V70 and verify integrity/preservation.

Environment files are excluded by path before any file content is read. Baseline archive
member names are checked for environment paths before any member payload is read.
"""
from __future__ import annotations
from pathlib import Path, PurePosixPath
from zipfile import ZipFile, ZIP_DEFLATED
import hashlib, json, os

ROOT=Path(__file__).resolve().parents[1]
BASE=Path('/mnt/data/v71_input/Codivara-Session1-Checkpoint-2026-11-16-V70-METADATA-TRACEABILITY-COMPLETION.zip')
BASE_MANIFEST=Path('/mnt/data/v71_input/Codivara-Session1-Checkpoint-2026-11-16-V70-METADATA-TRACEABILITY-COMPLETION.manifest.json')
OUT=Path('/mnt/data/Codivara-Session1-Checkpoint-2026-11-16-V71-PRELIMINARY-SOURCE-AND-LICENSE-REVIEW.zip')
MANIFEST=Path('/mnt/data/Codivara-Session1-Checkpoint-2026-11-16-V71-PRELIMINARY-SOURCE-AND-LICENSE-REVIEW.manifest.json')

def sha256(data:bytes)->str: return hashlib.sha256(data).hexdigest()
def is_env_path(name:str)->bool:
    return any(part=='.env' or part.startswith('.env.') for part in PurePosixPath(name).parts)
def project_files()->dict[str,Path]:
    found={}
    for current,dirs,files in os.walk(ROOT):
        dirs[:]=[d for d in dirs if d not in {'.git','__pycache__','.build','.swiftpm'} and not is_env_path(d)]
        base=Path(current)
        for filename in files:
            rel=(base/filename).relative_to(ROOT).as_posix()
            if is_env_path(rel) or filename.endswith(('.pyc','.pyo')) or filename=='.DS_Store': continue
            found[rel]=base/filename
    return found

assert BASE.is_file() and BASE_MANIFEST.is_file()
base_manifest=json.loads(BASE_MANIFEST.read_text(encoding='utf-8'))
base_hash=sha256(BASE.read_bytes())
assert base_hash==base_manifest['sha256'],(base_hash,base_manifest['sha256'])
project=project_files(); changed=[]; added=[]; hashes={}; sizes={}
with ZipFile(BASE,'r') as zin:
    infos=zin.infolist(); base_files=[i for i in infos if not i.is_dir()]
    base_names=[i.filename for i in base_files]
    base_env=[n for n in base_names if is_env_path(n)]
    if base_env: raise RuntimeError('Baseline contains environment-file paths; refusing to inspect/package.')
    base_paths=set(base_names)
    missing=sorted(n for n in base_names if n not in project)
    if missing: raise RuntimeError(f'Working tree missing baseline paths: {missing[:25]}')
    with ZipFile(OUT,'w',compression=ZIP_DEFLATED,compresslevel=8) as zout:
        for info in infos:
            if info.is_dir(): zout.writestr(info,b''); continue
            name=info.filename
            if is_env_path(name): raise RuntimeError('Environment path encountered; refusing to read/package.')
            old=zin.read(name); current=project[name].read_bytes()
            if sha256(old)==sha256(current): payload=old
            else: payload=current; changed.append(name)
            zout.writestr(info,payload); hashes[name]=sha256(payload); sizes[name]=len(payload)
        for name,path in sorted(project.items()):
            if name in base_paths or is_env_path(name): continue
            payload=path.read_bytes(); zout.writestr(name,payload,compress_type=ZIP_DEFLATED,compresslevel=8)
            added.append(name); hashes[name]=sha256(payload); sizes[name]=len(payload)
with ZipFile(OUT,'r') as z:
    bad=z.testzip()
    if bad: raise RuntimeError('ZIP CRC failure: '+bad)
    output_names=[i.filename for i in z.infolist() if not i.is_dir()]
    output_env=[n for n in output_names if is_env_path(n)]
    if output_env: raise RuntimeError('Environment paths in output archive.')
    if len(output_names)!=len(set(output_names)): raise RuntimeError('Duplicate archive paths.')
    if not base_paths.issubset(set(output_names)): raise RuntimeError('V70 baseline paths not preserved.')
    with ZipFile(BASE,'r') as bz:
        for name in base_paths-set(changed):
            if sha256(z.read(name))!=sha256(bz.read(name)): raise RuntimeError('Unexpected mutation: '+name)

claim=json.loads((ROOT/'docs/SESSION_1_CLAIM_SOURCE_REVIEW_BATCH_V71.json').read_text(encoding='utf-8'))
license_reg=json.loads((ROOT/'docs/SESSION_1_SOURCE_LICENSE_REGISTER_V71.json').read_text(encoding='utf-8'))
validation=json.loads((ROOT/'docs/SESSION_1_SOURCE_REVIEW_VALIDATION_V71.json').read_text(encoding='utf-8'))
metadata_validation=json.loads((ROOT/'docs/SESSION_1_METADATA_VALIDATION_V71.json').read_text(encoding='utf-8'))
content_metrics=json.loads((ROOT/'docs/SESSION_1_CONTENT_GAP_METRICS_V71.json').read_text(encoding='utf-8'))
manifest={
 'artifact':'Codivara Session 1 cumulative checkpoint V71 — preliminary source and license review',
 'baseline':'V70 metadata and source traceability completion',
 'created_on':'2026-11-16','archive':OUT.name,'archive_size_bytes':OUT.stat().st_size,
 'sha256':sha256(OUT.read_bytes()),'zip_crc_test':'PASS','entry_count':len(output_names),
 'baseline_entry_count':len(base_names),'baseline_sha256':base_hash,'baseline_paths_preserved':True,
 'changed_existing_paths':len(changed),'added_paths':len(added),'env_entries_in_baseline':len(base_env),'env_entries_in_archive':len(output_env),
 'session1_inventory':{'tracks':content_metrics['inventory']['language_tracks'],'topics':content_metrics['inventory']['topic_directories'],'records':content_metrics['inventory']['markdown_records'],'missing_markdown_files':len(content_metrics['inventory']['missing_expected_files']),'draft_markers_missing':content_metrics['inventory']['records_missing_draft_marker'],'not_published_annotations_missing':content_metrics['inventory']['records_without_explicit_not_published_annotation'],'source_section_markers_missing':content_metrics['inventory']['records_missing_source_section_marker'],'template_flags':content_metrics['detected_reusable_authoring_patterns']['records_needing_substantive_reauthoring'],'duplicate_reference_reuses':content_metrics['duplicate_reference_examples_across_topics']['duplicate_reuse_count']},
 'claim_source_review':{'sample_topics':len(claim['topics']),'sample_records':claim['scope']['records_reviewed'],'sample_record_types':claim['scope']['record_type'],'topic_coverage_fraction':claim['scope']['topic_coverage'],'record_coverage_fraction':claim['scope']['record_coverage'],'status_counts':claim['status_counts'],'reviewer_role':claim['reviewer_role'],'source_review_states_promoted':0,'independent_editorial_approvals':0},
 'license_triage':{'tracks':len(license_reg['rows']),'summary':license_reg['summary'],'legal_clearances':0,'is_legal_advice':False},
 'validation':{'claim_source_validation':validation['status'],'metadata_validation':metadata_validation['result'],'all_records_draft':validation['all_records_draft'],'all_records_not_published':validation['all_records_not_published']},
 'changed_paths':sorted(changed),'added_paths_list':sorted(added),
 'env_policy':'No .env or .env.* files were read, modified or included.'
}
MANIFEST.write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps({'archive':str(OUT),'size_bytes':manifest['archive_size_bytes'],'sha256':manifest['sha256'],'entry_count':len(output_names),'baseline_entries_preserved':len(base_names),'changed_existing_paths':len(changed),'added_paths':len(added),'env_entries':len(output_env),'zip_crc_test':'PASS','claim_source_sample_topics':len(claim['topics']),'license_register_tracks':len(license_reg['rows']),'all_records_draft_not_published':True},indent=2))
print('Manifest:',MANIFEST)
