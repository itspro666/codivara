#!/usr/bin/env python3
"""Static guardrails for V60 Rust source-link repairs and C++ edition-status notes.

This validates metadata consistency only. It does not approve any content or change
source/editorial/publication states.
"""
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
OLD_SEND = 'https://doc.rust-lang.org/stable/book/ch16-04-extensible-concurrency-with-send-and-sync.html'
NEW_SEND = 'https://doc.rust-lang.org/stable/book/ch16-04-extensible-concurrency-sync-and-send.html'
OLD_ASYNC = 'https://doc.rust-lang.org/stable/book/ch17-01-futures-and-the-async-syntax.html'
NEW_ASYNC = 'https://doc.rust-lang.org/stable/book/ch17-01-futures-and-syntax.html'
CPP_MARKER = 'ISO/IEC 14882:2020'
RUST_MARKER = 'OFFICIAL_STABLE_RUST_BOOK_PAGES_OPENED_AND_CHECKED_ON_2026-11-15'

checks = []
errors = []

def check(name, condition, detail=''):
    checks.append(name)
    if condition:
        print(f'PASS {name}')
    else:
        errors.append(name)
        print(f'FAIL {name}' + (f': {detail}' if detail else ''))

def read_json(relative):
    return json.loads((ROOT / relative).read_text(encoding='utf-8'))

rust_map = read_json('content/rust-track-source-mapping-v1.json')
cpp_map = read_json('content/cpp-track-source-mapping-v1.json')
catalog = read_json('content/source-catalogue.json')
manifest = read_json('content/library-manifest.json')
rust_files = sorted((ROOT / 'content/library/rust').glob('**/*.md'))
cpp_files = sorted((ROOT / 'content/library/cpp').glob('**/*.md'))

# Canonical Rust chapter path and map metadata.
rust_map_urls = [
    source['url']
    for topic_sources in rust_map['topics'].values()
    for source in topic_sources
]
check('Rust source map retains 12 topics', len(rust_map['topics']) == 12)
check('Rust Send/Sync canonical URL in map', NEW_SEND in rust_map_urls)
check('Rust Futures/Async canonical URL in map', NEW_ASYNC in rust_map_urls)
check('Old Rust chapter slugs removed from map', OLD_SEND not in rust_map_urls and OLD_ASYNC not in rust_map_urls)
check('Rust page-level confirmation does not approve source review', RUST_MARKER in rust_map.get('bodyVerification', '') and 'PENDING' in rust_map.get('status', ''))

# Catalogue mirrors both canonical URLs and preserves pending state.
rust_catalog_topics = {
    topic['slug']: topic.get('sourceReview', {})
    for language in catalog['languages'] if language.get('slug') == 'rust'
    for topic in language['topics']
}
check('Rust catalogue includes both corrected deep links',
      NEW_SEND in [r['url'] for r in rust_catalog_topics['concurrency-send-and-sync']['references']] and
      NEW_ASYNC in [r['url'] for r in rust_catalog_topics['macros-async-rust-and-performance']['references']])
check('Rust catalogue review states remain pending',
      all('PENDING' in rust_catalog_topics[s]['status'] and RUST_MARKER in rust_catalog_topics[s]['bodyVerification']
          for s in ('concurrency-send-and-sync', 'macros-async-rust-and-performance')))
check('Rust draft records updated and retain DRAFT state',
      len(rust_files) == 36 and all('Status: DRAFT' in f.read_text(encoding='utf-8') for f in rust_files))
check('No retired Rust slugs remain in map/catalogue/records',
      all(OLD_SEND not in p.read_text(encoding='utf-8') and OLD_ASYNC not in p.read_text(encoding='utf-8')
          for p in [ROOT/'content/rust-track-source-mapping-v1.json', ROOT/'content/source-catalogue.json', *rust_files]))
check('Rust records remain unpublished and trusted-runner pending',
      all('Publication: NOT_PUBLISHED' in f.read_text(encoding='utf-8') and
          'Code verification: PENDING_TRUSTED_RUNNER' in f.read_text(encoding='utf-8') and
          'Editorial review: PENDING_INDEPENDENT_REVIEW' in f.read_text(encoding='utf-8') for f in rust_files))

# C++ status note and all affected draft records.
cpp_catalog_topics = [topic.get('sourceReview', {}) for language in catalog['languages']
                      if language.get('slug') == 'cpp' for topic in language['topics']]
check('C++20 remains the explicit track baseline with ISO status recorded',
      'C++20 curriculum baseline' in cpp_map.get('sourceEdition', '') and CPP_MARKER in cpp_map.get('sourceEdition', '') and 'withdrawn' in cpp_map.get('sourceEdition', '') and '14882:2024' in cpp_map.get('sourceEdition', ''))
check('C++ live draft remains non-normative pending reconciliation',
      'working draft' in cpp_map.get('sourceEdition', '') and ('reconciliation' in cpp_map.get('bodyVerification', '').lower() or 'comparison' in cpp_map.get('bodyVerification', '').lower()) and 'pending' in cpp_map.get('bodyVerification', '').lower())
check('C++ catalogue updated for all 12 topics with review pending',
      len(cpp_catalog_topics) == 12 and all(CPP_MARKER in s.get('sourceEdition', '') and
          'withdrawn' in s.get('sourceEdition', '') and '14882:2024' in s.get('sourceEdition', '') and
          'PENDING' in s.get('status', '') for s in cpp_catalog_topics))
check('All 36 C++ draft records carry the current edition caveat',
      len(cpp_files) == 36 and all(CPP_MARKER in f.read_text(encoding='utf-8') and
          'withdrawn' in f.read_text(encoding='utf-8') and '14882:2024' in f.read_text(encoding='utf-8') and
          'Status: DRAFT' in f.read_text(encoding='utf-8') and
          'Publication: NOT_PUBLISHED' in f.read_text(encoding='utf-8') for f in cpp_files))

# Catalogue inventory and publishing state are unchanged.
check('Library manifest inventory and draft-only state preserved',
      manifest.get('language_count') == 15 and manifest.get('topic_count') == 180 and
      manifest.get('content_records') == 540 and manifest.get('all_records_status') == 'DRAFT' and
      manifest.get('content_revision') in {'V60_RUST_BOOK_CANONICAL_LINK_REPAIR_AND_CPP_EDITION_STATUS_NOTE', 'V64_CPP_TRACK_SUBSTANTIVE_AUTHORING_BATCH'})
check('README points to current V64 handoff docs',
      'docs/SESSION_1_PROGRESS_V64.md' in (ROOT/'README.md').read_text(encoding='utf-8') and
      'docs/SESSION_1_RELEASE_GATE_MATRIX_V64.md' in (ROOT/'README.md').read_text(encoding='utf-8'))

print(f'V60 source research validation: {len(checks)-len(errors)}/{len(checks)} checks passed; {len(errors)} failed')
if errors:
    sys.exit(1)
