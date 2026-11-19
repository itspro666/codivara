#!/usr/bin/env python3
"""Browser acceptance and WCAG accessibility smoke tests for a live Codivara stack.

This test deliberately exercises the built Docker/Nginx frontend and backend API
through the browser-visible origin. It does not use mocked API responses.
"""
from __future__ import annotations

import json
import os
import re
import sys
import time
import traceback
from pathlib import Path
from typing import Any

from playwright.sync_api import Browser, Page, expect, sync_playwright

WEB = os.environ.get("CODIVARA_WEB", "http://127.0.0.1:3000").rstrip("/")
RUN_ID = os.environ.get("GITHUB_RUN_ID", str(int(time.time())))
RUN_ATTEMPT = os.environ.get("GITHUB_RUN_ATTEMPT", "1")
EMAIL = os.environ.get(
    "CODIVARA_E2E_EMAIL",
    f"codivara-browser-{RUN_ID}-{RUN_ATTEMPT}@example.invalid",
)
PASSWORD = os.environ.get("CODIVARA_E2E_PASSWORD", "CI-E2E-Password#2026")
DISPLAY_NAME = f"Codivara E2E {RUN_ID}"
ARTIFACT_DIR = Path(os.environ.get("CODIVARA_ARTIFACT_DIR", "browser-acceptance-artifacts"))
AXE_SCRIPT_URL = f"{WEB}/__ci_axe.min.js"
ACCESSIBILITY_TAGS = ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"]


def check(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)
    print(f"PASS {message}")


def scan_accessibility(page: Page, route_name: str, reports: list[dict[str, Any]]) -> None:
    """Run axe-core WCAG A/AA rules and fail on serious or critical violations."""
    # Load axe as a same-origin static asset. The application CSP intentionally
    # blocks inline scripts, so do not weaken CSP or inject an inline bundle.
    page.add_script_tag(url=AXE_SCRIPT_URL)
    result = page.evaluate(
        """async (tags) => {
          const result = await window.axe.run(document, {
            runOnly: { type: 'tag', values: tags },
            resultTypes: ['violations', 'incomplete']
          });
          return {
            violations: result.violations.map((item) => ({
              id: item.id,
              impact: item.impact,
              help: item.help,
              helpUrl: item.helpUrl,
              nodes: item.nodes.map((node) => ({
                target: node.target,
                summary: node.failureSummary,
                html: node.html.slice(0, 500)
              }))
            })),
            incomplete: result.incomplete.map((item) => ({
              id: item.id,
              impact: item.impact,
              help: item.help,
              helpUrl: item.helpUrl,
              nodes: item.nodes.map((node) => ({
                target: node.target,
                html: node.html.slice(0, 500),
                summary: node.failureSummary,
                checks: [...(node.any ?? []), ...(node.all ?? []), ...(node.none ?? [])].map((check) => ({
                  id: check.id,
                  impact: check.impact,
                  message: check.message,
                  data: check.data
                })),
                relatedNodes: (node.relatedNodes ?? []).map((related) => ({
                  target: related.target,
                  html: related.html.slice(0, 300)
                }))
              }))
            }))
          };
        }""",
        ACCESSIBILITY_TAGS,
    )
    incomplete_count = len(result["incomplete"])
    report = {
        "route": route_name,
        "url": page.url,
        "viewport": page.evaluate("({width: innerWidth, height: innerHeight})"),
        "violations": result["violations"],
        "incomplete": result["incomplete"],
        "incomplete_count": incomplete_count,
    }
    reports.append(report)
    severe = [
        item for item in result["violations"]
        if item.get("impact") in {"critical", "serious"}
    ]
    print(
        f"ACCESSIBILITY {route_name}: {len(result['violations'])} total violations; "
        f"{len(severe)} serious/critical; {incomplete_count} needs manual review"
    )
    for item in severe:
        targets = [node["target"] for node in item.get("nodes", [])[:5]]
        print(f"  {item['impact']} {item['id']}: {item['help']} targets={targets}")
    for item in result["incomplete"]:
        targets = [node["target"] for node in item.get("nodes", [])[:5]]
        print(f"  MANUAL REVIEW {item['id']}: {item['help']} targets={targets}")
    check(not severe, f"{route_name} has no serious or critical WCAG A/AA axe violations")


def verify_auth_fields(page: Page) -> None:
    expect(page.get_by_label("Email address")).to_be_visible()
    expect(page.get_by_label("Password", exact=True)).to_be_visible()


def verify_theme_bootstrap(browser: Browser) -> None:
    """Verify persisted theme is applied before the app bundle under strict CSP."""
    context = browser.new_context(viewport={"width": 390, "height": 844})
    page = context.new_page()
    console_errors: list[str] = []
    page.on(
        "console",
        lambda message: console_errors.append(message.text) if message.type == "error" else None,
    )
    origin = json.dumps(WEB)
    page.add_init_script(
        f"if (window.location.origin === {origin}) "
        "{ window.localStorage.setItem('backendatlas.theme', 'dark'); }"
    )
    try:
        page.goto(f"{WEB}/login", wait_until="domcontentloaded")
        expect(page.locator("html")).to_have_attribute("data-theme", "dark")
        check(
            not console_errors,
            f"same-origin theme bootstrap is CSP-compatible with no console errors ({len(console_errors)} errors)",
        )
    finally:
        context.close()


def run_browser_acceptance(browser: Browser, reports: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], list[str]]:
    page_errors: list[str] = []
    console_errors: list[str] = []
    context = browser.new_context(
        viewport={"width": 1440, "height": 1000},
        device_scale_factor=1,
        reduced_motion="reduce",
    )
    context.tracing.start(screenshots=True, snapshots=True, sources=True)
    page = context.new_page()
    page.on("pageerror", lambda error: page_errors.append(str(error)))
    page.on("console", lambda message: console_errors.append(message.text) if message.type == "error" else None)

    try:
        # 1. Anonymous access to a protected route must return to the login screen.
        page.goto(f"{WEB}/study-plan", wait_until="domcontentloaded")
        expect(page).to_have_url(re.compile(r"/login$"))
        expect(page.get_by_role("heading", name="Sign in to your workspace")).to_be_visible()
        verify_auth_fields(page)
        scan_accessibility(page, "login-anonymous", reports)
        print("PASS anonymous protected-route redirect")

        # 2. Registration link, labelled fields, password confirmation and session creation.
        page.get_by_role("link", name="Create an account").click()
        expect(page).to_have_url(re.compile(r"/register$"))
        expect(page.get_by_role("heading", name="Make room to grow")).to_be_visible()
        expect(page.get_by_label("Your name")).to_be_visible()
        expect(page.get_by_label("Confirm password")).to_be_visible()
        scan_accessibility(page, "register", reports)

        page.get_by_label("Your name").fill(DISPLAY_NAME)
        page.get_by_label("Email address").fill(EMAIL)
        page.get_by_label("Password", exact=True).fill(PASSWORD)
        page.get_by_label("Confirm password").fill(PASSWORD)
        page.get_by_role("button", name=re.compile(r"^Create account")).click()

        # The protected destination must survive the login -> registration hand-off.
        # This flow began at /study-plan, so successful registration should return there,
        # not discard the learner's intended destination and force the dashboard.
        expect(page).to_have_url(re.compile(r"/study-plan$"), timeout=45_000)
        expect(page.get_by_role("heading", name="Your study plan")).to_be_visible(timeout=30_000)
        expect(page.get_by_role("button", name="Sign out")).to_be_visible()
        check(page.url.rstrip("/") == f"{WEB}/study-plan", "registration creates a session and returns to the originally requested protected page")
        scan_accessibility(page, "study-plan-authenticated", reports)
        page.screenshot(path=str(ARTIFACT_DIR / "study-plan.png"), full_page=True)

        # 3. Core learner navigation and the keyboard-accessible global search affordance.
        page.get_by_role("link", name="DSA roadmap").click()
        expect(page).to_have_url(re.compile(r"/dsa$"))
        expect(page.get_by_role("heading", name="Build problem-solving depth.")).to_be_visible(timeout=30_000)
        expect(page.get_by_label("Search DSA topics")).to_be_visible()
        scan_accessibility(page, "dsa-catalog", reports)
        page.keyboard.press("/")
        search = page.get_by_role("combobox", name="Search all Codivara content")
        expect(search).to_be_focused()
        page.keyboard.press("Escape")
        check(True, "DSA navigation and slash-key global-search shortcut work")

        # 4. Ordinary USER accounts must not enter the administrator workspace.
        page.goto(f"{WEB}/admin", wait_until="domcontentloaded")
        expect(page).to_have_url(re.compile(r"/$"))
        expect(page.get_by_role("button", name="Sign out")).to_be_visible()
        expect(page.get_by_role("heading", name=re.compile(r"Welcome back, Codivara"))).to_be_visible()
        check(not page.get_by_role("heading", name="Admin studio").count(), "USER is redirected away from the administrator UI")

        # 5. Logout, protected-route redirect and login must preserve the requested destination.
        page.get_by_role("button", name="Sign out").click()
        expect(page).to_have_url(re.compile(r"/login$"))
        page.goto(f"{WEB}/study-plan", wait_until="domcontentloaded")
        expect(page).to_have_url(re.compile(r"/login$"))
        verify_auth_fields(page)
        page.get_by_label("Email address").fill(EMAIL)
        page.get_by_label("Password", exact=True).fill(PASSWORD)
        page.get_by_role("button", name=re.compile(r"^Sign in")).click()
        expect(page).to_have_url(re.compile(r"/study-plan$"), timeout=30_000)
        expect(page.get_by_role("heading", name=re.compile(r"Study plan"))).to_be_visible(timeout=30_000)
        check(True, "logout, login and protected deep-link return work")

        # 6. Responsive navigation must expose an operable mobile menu.
        mobile = context.new_page()
        mobile.on("pageerror", lambda error: page_errors.append(str(error)))
        mobile.on("console", lambda message: console_errors.append(message.text) if message.type == "error" else None)
        mobile.set_viewport_size({"width": 390, "height": 844})
        mobile.goto(f"{WEB}/dsa", wait_until="domcontentloaded")
        expect(mobile.get_by_role("heading", name="Build problem-solving depth.")).to_be_visible(timeout=30_000)
        mobile.get_by_role("button", name="Open menu").click()
        expect(mobile.get_by_role("button", name="Close menu")).to_be_visible()
        expect(mobile.get_by_role("navigation", name="Main navigation").get_by_role("link", name="DSA roadmap")).to_be_visible()
        mobile.get_by_role("button", name="Close menu").click()
        check(True, "mobile navigation opens and closes using labelled controls")

        check(not console_errors, f"browser completed without browser console errors ({len(console_errors)} errors)")
        check(not page_errors, f"browser completed without uncaught JavaScript errors ({len(page_errors)} errors)")
        return reports, [*console_errors, *page_errors]
    finally:
        try:
            context.tracing.stop(path=str(ARTIFACT_DIR / "playwright-trace.zip"))
        except Exception:
            pass
        context.close()


def main() -> int:
    ARTIFACT_DIR.mkdir(parents=True, exist_ok=True)
    if not EMAIL or not PASSWORD:
        raise RuntimeError("Browser test identity and password must be non-empty")
    reports: list[dict[str, Any]] = []
    failure: str | None = None

    try:
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(headless=True)
            try:
                verify_theme_bootstrap(browser)
                run_browser_acceptance(browser, reports)
            finally:
                browser.close()
    except Exception:
        failure = traceback.format_exc()
        print(failure, file=sys.stderr)
        try:
            (ARTIFACT_DIR / "failure.txt").write_text(failure, encoding="utf-8")
        except OSError:
            pass
    finally:
        (ARTIFACT_DIR / "accessibility-report.json").write_text(
            json.dumps(
                {
                    "web_origin": WEB,
                    "run_id": RUN_ID,
                    "run_attempt": RUN_ATTEMPT,
                    "axe_version": "4.14.1",
                    "accessibility_tags": ACCESSIBILITY_TAGS,
                    "reports": reports,
                    "failure": failure,
                },
                indent=2,
            ),
            encoding="utf-8",
        )

    if failure:
        return 1
    print(
        f"Codivara browser acceptance passed: protected routing, registration, "
        f"login/logout, learner navigation, mobile navigation and {len(reports)} "
        f"WCAG A/AA accessibility scans."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
