#!/usr/bin/env python3
"""Validate critical Codivara CI wiring without requiring a YAML dependency.

This checks workflow references and safety invariants; GitHub Actions remains the
source of truth for actual job execution and runner behavior.
"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = ROOT / '.github/workflows/ci.yml'


def main() -> None:
    text = WORKFLOW.read_text(encoding='utf-8')
    checks = 0

    def check(condition: bool, message: str) -> None:
        nonlocal checks
        checks += 1
        if not condition:
            raise SystemExit(f'FAIL: {message}')
        print(f'PASS: {message}')

    check('permissions:\n  contents: read' in text,
          'workflow token permissions remain read-only')

    script_refs = sorted(set(re.findall(
        r'python(?:3)?\s+(scripts/[A-Za-z0-9_.-]+\.py)', text
    )))
    missing = [name for name in script_refs if not (ROOT / name).is_file()]
    check(not missing,
          f'all {len(script_refs)} referenced Python scripts exist' +
          (f'; missing={missing}' if missing else ''))

    check('python scripts/validate_session1_claim_source_review_v75.py' in text,
          '180-topic claim-to-source traceability and 540-record draft gate are part of CI')

    check('python -m unittest discover -s runner/tests -v' in text,
          'runner unit tests are part of CI')
    check('mvn --batch-mode --no-transfer-progress verify' in text,
          'backend Maven verification is part of CI')
    check('run: npm test' in text and 'run: npm run typecheck' in text
          and 'run: npm run build' in text,
          'frontend tests, typecheck and production build are part of CI')
    check('docker compose down --remove-orphans' in text,
          'Docker cleanup preserves named volumes')
    check(not re.search(r'docker\s+compose\s+down[^\n]*\s-v(?:\s|$)', text),
          'CI does not delete Docker volumes')
    check('needs: [content-validation, backend, frontend, runner-validation]' in text,
          'Docker integration waits for all prerequisite jobs')
    check('python3 scripts/ci_browser_accessibility.py' in text
          and 'playwright==1.65.2' in text
          and 'axe-core@4.14.1' in text,
          'pinned real-browser and WCAG accessibility acceptance runs in Docker CI')
    check('scripts/ci_browser_accessibility.py' in script_refs,
          'browser acceptance script is tracked by the workflow reference audit')
    check('CORS_ALLOWED_ORIGINS: http://127.0.0.1:3000' in text,
          'Docker browser suite frontend origin is explicitly allowed by the CI-only CORS configuration')
    axe_asset_copy = 'cp node_modules/axe-core/axe.min.js public/__ci_axe.min.js'
    test_script = (ROOT / 'scripts/ci_browser_accessibility.py').read_text(encoding='utf-8')
    check(axe_asset_copy in text
          and text.index(axe_asset_copy) < text.index('Build and start full Docker Compose stack')
          and 'page.add_script_tag(url=AXE_SCRIPT_URL)' in test_script,
          'axe-core is served same-origin before Docker build without weakening the CSP')

    layout = (ROOT / 'frontend/src/components/AppLayout.tsx').read_text(encoding='utf-8')
    styles = (ROOT / 'frontend/src/styles.css').read_text(encoding='utf-8')
    check('role="combobox"' in layout
          and 'aria-autocomplete="list"' in layout
          and 'aria-haspopup="listbox"' in layout
          and 'aria-controls="global-search-suggestions"' in layout
          and 'role="listbox"' in layout
          and 'aria-label="Search suggestions"' in layout
          and 'hidden={!(searchFocused && searchSuggestions.length > 0)}' in layout,
          'global search exposes a valid combobox and persistently controlled listbox')
    check('get_by_role("combobox", name="Search all Codivara content")' in test_script,
          'browser keyboard-shortcut acceptance locates the accessible search combobox role')
    check('--muted:#5f6b80' in styles
          and ':root:not([data-theme="dark"]) .main-shell .section-eyebrow' in styles
          and ':root:not([data-theme="dark"]) .question-card p' in styles
          and ':root:not([data-theme="dark"]) .dsa-topic-card > p' in styles
          and ':root:not([data-theme="dark"]) .dsa-integrity-note p' in styles,
          'light-theme dashboard and DSA text use corrected high-contrast colors')

    index_html = (ROOT / 'frontend/index.html').read_text(encoding='utf-8')
    theme_bootstrap = ROOT / 'frontend/public/theme-init.js'
    check('src="/theme-init.js"' in index_html
          and '<script>' not in index_html.lower()
          and theme_bootstrap.is_file(),
          'persisted-theme bootstrap is an external same-origin asset with no inline script')
    bootstrap = theme_bootstrap.read_text(encoding='utf-8') if theme_bootstrap.is_file() else ''
    check("backendatlas.theme" in bootstrap and "document.documentElement.dataset.theme" in bootstrap,
          'external theme bootstrap restores the saved theme before the app bundle')
    check('page.add_init_script(' in test_script
          and 'data-theme", "dark"' in test_script
          and 'message.type == "error"' in test_script
          and 'browser completed without browser console errors' in test_script,
          'browser acceptance verifies persisted theme and fails on console/CSP errors')

    check('"incomplete_checks": result["incomplete"]' in test_script
          and 'result.incomplete.map((item)' in test_script
          and 'failureSummary' in test_script
          and 'check.message' in test_script
          and '"incomplete_count": result["incompleteCount"]' in test_script,
          'browser report preserves actionable axe incomplete rule and node details for human review')

    print(f'Codivara CI workflow contract validation: {checks}/{checks} passed')
    print('Static workflow inspection only; GitHub-hosted job execution is separate.')


if __name__ == '__main__':
    main()
