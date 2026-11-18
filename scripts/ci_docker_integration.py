#!/usr/bin/env python3
"""Black-box Codivara integration smoke tests against the Docker Compose stack."""
from __future__ import annotations

import base64
import hashlib
import json
import os
import subprocess
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone

API = os.environ.get("CODIVARA_API", "http://127.0.0.1:8085")
WEB = os.environ.get("CODIVARA_WEB", "http://127.0.0.1:3000")
ADMIN_EMAIL = os.environ["ADMIN_EMAIL"]
ADMIN_PASSWORD = os.environ["ADMIN_PASSWORD"]
RUN_ID = os.environ.get("GITHUB_RUN_ID", str(int(time.time())))
RUN_ATTEMPT = os.environ.get("GITHUB_RUN_ATTEMPT", "1")
SUFFIX = f"{RUN_ID}-{RUN_ATTEMPT}"


def request(method: str, path: str, *, token: str | None = None, body: dict | None = None,
            base: str = API) -> tuple[int, object, dict[str, str]]:
    data = None if body is None else json.dumps(body).encode("utf-8")
    headers = {"Accept": "application/json"}
    if data is not None:
        headers["Content-Type"] = "application/json"
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(base + path, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=12) as response:
            raw = response.read()
            content_type = response.headers.get("Content-Type", "")
            parsed = json.loads(raw.decode("utf-8")) if raw and "json" in content_type else raw.decode("utf-8", "replace")
            return response.status, parsed, dict(response.headers.items())
    except urllib.error.HTTPError as exc:
        raw = exc.read()
        try:
            parsed = json.loads(raw.decode("utf-8")) if raw else None
        except json.JSONDecodeError:
            parsed = raw.decode("utf-8", "replace")
        return exc.code, parsed, dict(exc.headers.items())


def expect(status: int, expected: int | tuple[int, ...], label: str, payload: object = None) -> None:
    allowed = (expected,) if isinstance(expected, int) else expected
    if status not in allowed:
        raise AssertionError(f"{label}: expected HTTP {allowed}, received {status}; body={payload!r}")
    print(f"PASS {label}: HTTP {status}")


def wait_for_services() -> None:
    deadline = time.time() + 240
    last = "not checked"
    while time.time() < deadline:
        try:
            status, payload, _ = request("GET", "/actuator/health")
            if status == 200 and isinstance(payload, dict) and payload.get("status") == "UP":
                print("PASS backend health: UP")
                break
            last = f"HTTP {status}: {payload!r}"
        except Exception as exc:  # service may still be starting
            last = repr(exc)
        time.sleep(4)
    else:
        raise RuntimeError(f"Backend did not become healthy: {last}")

    deadline = time.time() + 90
    while time.time() < deadline:
        try:
            status, payload, _ = request("GET", "/healthz", base=WEB)
            if status == 200 and payload == "ok":
                print("PASS frontend health: ok")
                return
            last = f"HTTP {status}: {payload!r}"
        except Exception as exc:
            last = repr(exc)
        time.sleep(3)
    raise RuntimeError(f"Frontend did not become healthy: {last}")


def mysql(sql: str) -> None:
    command = [
        "docker", "compose", "exec", "-T", "mysql", "sh", "-c",
        'MYSQL_PWD="$MYSQL_PASSWORD" exec mysql -u"$MYSQL_USER" backend_atlas -Nse "$1"',
        "codivara-mysql-fixture", sql,
    ]
    result = subprocess.run(command, text=True, capture_output=True, check=False)
    if result.returncode != 0:
        raise RuntimeError(f"MySQL integration fixture update failed: {result.stderr.strip()}")


def mysql_scalar(sql: str) -> str:
    command = [
        "docker", "compose", "exec", "-T", "mysql", "sh", "-c",
        'MYSQL_PWD="$MYSQL_PASSWORD" exec mysql -u"$MYSQL_USER" backend_atlas -Nse "$1"',
        "codivara-mysql-fixture", sql,
    ]
    result = subprocess.run(command, text=True, capture_output=True, check=False)
    if result.returncode != 0:
        raise RuntimeError(f"MySQL integration query failed: {result.stderr.strip()}")
    return result.stdout.strip()


def sql_string(value: str) -> str:
    return "'" + value.replace("\\", "\\\\").replace("'", "\\'") + "'"


def tamper_role_claim(token: str, role: str) -> str:
    """Change a JWT claim without its signing key; the API must reject the signature."""
    parts = token.split(".")
    if len(parts) != 3:
        raise AssertionError("Application returned a malformed JWT")
    payload = json.loads(base64.urlsafe_b64decode(parts[1] + "=" * (-len(parts[1]) % 4)))
    payload["role"] = role
    encoded = base64.urlsafe_b64encode(json.dumps(payload, separators=(",", ":")).encode()).rstrip(b"=").decode()
    return f"{parts[0]}.{encoded}.{parts[2]}"


def assert_security_headers() -> None:
    status, body, headers = request("GET", "/", base=WEB)
    expect(status, 200, "frontend serves SPA")
    normalized = {key.lower(): value for key, value in headers.items()}
    required = {
        "content-security-policy": "frame-ancestors 'none'",
        "x-content-type-options": "nosniff",
        "x-frame-options": "DENY",
        "referrer-policy": "strict-origin-when-cross-origin",
        "permissions-policy": "camera=()",
        "cross-origin-resource-policy": "same-origin",
    }
    for name, fragment in required.items():
        value = normalized.get(name, "")
        if fragment not in value:
            raise AssertionError(f"Missing/incorrect security header {name}: {value!r}")
        print(f"PASS frontend security header: {name}")


def auth_and_database_authorization() -> None:
    email = f"codivara-ci-user-{SUFFIX}@example.invalid"
    status, result, _ = request("POST", "/api/auth/register", body={
        "displayName": "Codivara CI User",
        "email": email,
        "password": "CI-User-Password#2026",
    })
    expect(status, 200, "registration")
    token = result["accessToken"]
    user_id = result["user"]["id"]

    status, _, _ = request("GET", "/api/auth/me", token=token)
    expect(status, 200, "newly registered user's identity endpoint")

    unique_lang = {
        "name": f"CI Authorization {SUFFIX}",
        "slug": f"ci-authorization-{SUFFIX}",
        "description": "Ephemeral Docker integration fixture.",
    }
    tampered = tamper_role_claim(token, "ADMIN")
    status, _, _ = request("GET", "/api/auth/me", token=tampered)
    expect(status, 401, "JWT with modified role claim and unchanged signature is rejected")

    # A valid USER token must be authenticated but cannot access ADMIN-only endpoints.
    # The backend unit test separately verifies a correctly signed ADMIN claim is ignored
    # when the account's current database role is USER.
    status, payload, _ = request("POST", "/api/admin/languages", token=token, body=unique_lang)
    expect(status, 403, "valid USER token cannot invoke administrator endpoint")

    # The same already-issued token must pick up a database promotion immediately.
    mysql(f"UPDATE app_users SET role='ADMIN' WHERE id={int(user_id)}")
    status, payload, _ = request("POST", "/api/admin/languages", token=token, body=unique_lang)
    expect(status, 200, "database role promotion applies to existing token")

    # A subsequent database downgrade must revoke ADMIN authority on the next request.
    mysql(f"UPDATE app_users SET role='USER' WHERE id={int(user_id)}")
    status, payload, _ = request("POST", "/api/admin/languages", token=token, body={
        **unique_lang, "name": unique_lang["name"] + " downgraded", "slug": unique_lang["slug"] + "-down",
    })
    expect(status, 403, "database role downgrade removes ADMIN access on next request")

    mysql(f"UPDATE app_users SET enabled=0 WHERE id={int(user_id)}")
    status, payload, _ = request("GET", "/api/auth/me", token=token)
    expect(status, (401, 403), "disabled account cannot use an existing token")


def content_review_and_search() -> None:
    status, result, _ = request("POST", "/api/auth/login", body={
        "email": ADMIN_EMAIL,
        "password": ADMIN_PASSWORD,
    })
    expect(status, 200, "administrator login")
    admin_token = result["accessToken"]

    status, languages, _ = request("GET", "/api/learning-content/languages")
    expect(status, 200, "public learning language catalogue")
    python_language = next((item for item in languages if str(item.get("slug", "")).lower() == "python"), None)
    if python_language is None:
        raise AssertionError("Seeded Python learning language was not found")

    status, topics, _ = request("GET", f"/api/learning-content/languages/python/topics")
    expect(status, 200, "public Python curriculum topics")
    if not topics:
        raise AssertionError("No published Python curriculum topics were returned")
    topic = topics[0]

    title = f"Codivara CI Publication Gate {SUFFIX}"
    slug = f"codivara-ci-publication-gate-{SUFFIX}"
    source_url = "https://docs.python.org/3/tutorial/"
    code = "def add(left, right):\n    return left + right\n\nprint(add(2, 3))\n"
    expected_output = "5\n"
    status, content, _ = request("POST", "/api/admin/learning-content/reference", token=admin_token, body={
        "languageId": python_language["id"],
        "topicId": topic["id"],
        "title": title,
        "slug": slug,
        "summary": "Temporary integration fixture; must remain unpublished.",
        "contentMarkdown": "# CI fixture\n\nThis record exists only to exercise the publication gate.",
        "codeLanguage": "Python",
        "languageVersion": "Python 3.13 (CI fixture)",
        "codeExample": code,
        "expectedOutput": expected_output,
        "explanation": "Temporary CI test content.",
        "officialSourceUrl": source_url,
        "sourceKind": "OFFICIAL_DOCUMENTATION",
        "sourceSectionHint": "The Python Tutorial",
        "sourceVersion": "Python 3.13 documentation (CI fixture)",
        "licenceNotes": "Integration fixture only.",
        "reviewStatus": "DRAFT",
        "codeVerificationStatus": "PENDING",
        "status": "DRAFT",
    })
    expect(status, 200, "admin creates a learning reference draft")
    content_id = content["id"]

    status, drafts, _ = request("GET", "/api/admin/learning-content/drafts?contentType=REFERENCE&limit=1000", token=admin_token)
    expect(status, 200, "admin can retrieve draft inventory")
    if not any(int(row["id"]) == int(content_id) and row["status"] == "DRAFT" for row in drafts):
        raise AssertionError("New reference is not present in the admin DRAFT inventory")
    print("PASS content management: newly created record is DRAFT")

    code_hash = hashlib.sha256(code.encode("utf-8")).hexdigest()
    output_hash = hashlib.sha256(expected_output.encode("utf-8")).hexdigest()
    manual_evidence = {
        "contentType": "REFERENCE",
        "contentId": content_id,
        "codeSha256": code_hash,
        "expectedOutputSha256": output_hash,
        "toolchainName": "Python",
        "toolchainVersion": "3.13 (manual smoke fixture)",
        "executionCommand": "python ci_fixture.py (manual attestation test payload)",
        "standardOutput": expected_output,
        "standardError": "",
        "exitCode": 0,
        "executionStatus": "MANUAL_ATTESTED",
        "environmentLabel": "GitHub Actions integration smoke test; not trusted runner evidence",
        "executedAt": datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z"),
        "reviewerNotes": "Verifies manual evidence cannot authorize publication.",
        "observedResult": "PASSED",
    }
    falsely_automated = {**manual_evidence, "executionStatus": "PASSED"}
    status, payload, _ = request("POST", "/api/admin/learning-content/verification", token=admin_token, body=falsely_automated)
    expect(status, 400, "manual evidence endpoint rejects caller-asserted automated PASSED status")

    status, evidence, _ = request("POST", "/api/admin/learning-content/verification", token=admin_token, body=manual_evidence)
    expect(status, 200, "manual execution observation is accepted as MANUAL_ATTESTED")
    if (evidence.get("codeVerificationStatus") != "MANUAL_ATTESTED"
            or evidence.get("evidenceOrigin") != "MANUAL_ATTESTED"
            or evidence.get("observedResult") != "PASSED"):
        raise AssertionError(f"Manual evidence was not classified correctly: {evidence!r}")

    source_review = {
        "contentType": "REFERENCE",
        "contentId": content_id,
        "sourceRecordUrl": source_url,
        "sourceUrl": source_url,
        "exactSection": "The Python Tutorial — tutorial section",
        "sourceVersion": "Python 3.13 documentation (CI integration fixture)",
        "reviewNotes": "CI workflow validates the source-review state transition only.",
    }
    status, _, _ = request("POST", "/api/admin/learning-content/source-review", token=admin_token, body=source_review)
    expect(status, 200, "administrator source-review action")

    status, review, _ = request("POST", "/api/admin/learning-content/review", token=admin_token, body={
        "contentType": "REFERENCE", "contentId": content_id,
        "reviewStatus": "VERIFIED", "reviewNotes": "CI integration fixture; source review prerequisite is present.",
    })
    expect(status, 200, "editorial review after source review")

    status, payload, _ = request("POST", "/api/admin/learning-content/publish", token=admin_token, body={
        "contentType": "REFERENCE", "contentId": content_id,
    })
    expect(status, 409, "MANUAL_ATTESTED evidence cannot publish code-bearing content")

    encoded_title = urllib.parse.quote(title)
    status, public_items, _ = request("GET", f"/api/learning-content/reference?q={encoded_title}")
    expect(status, 200, "public reference endpoint")
    if any(int(item.get("id", -1)) == int(content_id) for item in public_items):
        raise AssertionError("DRAFT reference leaked through the public reference endpoint")

    status, search, _ = request("GET", f"/api/search?q={encoded_title}&type=REFERENCE", token=admin_token)
    expect(status, 200, "universal search endpoint")
    results = search.get("results", []) if isinstance(search, dict) else []
    if any(int(item.get("id", -1)) == int(content_id) or item.get("title") == title for item in results):
        raise AssertionError("DRAFT reference leaked into universal search")
    print("PASS universal search: DRAFT content is excluded")



def dsa_learning_and_progress() -> None:
    status, categories, _ = request("GET", "/api/dsa/categories")
    expect(status, 200, "public DSA curriculum catalogue")
    if len(categories) != 8 or sum(len(category.get("topics", [])) for category in categories) != 36:
        raise AssertionError("DSA category/topic inventory differs from the release manifest")

    # Only the category/topic index is public. Detailed lessons, problem statements,
    # judge metadata and learner activity are account-protected resources.
    status, _, _ = request("GET", "/api/dsa/topics/arrays")
    expect(status, 401, "detailed DSA topic requires authentication")
    status, _, _ = request("GET", "/api/dsa/exercises")
    expect(status, 401, "DSA problem catalogue requires authentication")
    status, _, _ = request("GET", "/api/dsa/progress")
    expect(status, 401, "DSA learner progress requires authentication")
    status, _, _ = request("GET", "/api/dsa/topics/arrays/exercise-attempts")
    expect(status, 401, "DSA exercise attempts require authentication")
    status, _, _ = request("GET", "/api/dsa/exercises/1/judge-config")
    expect(status, 401, "DSA judge configuration requires authentication")
    status, _, _ = request("POST", "/api/dsa/exercises/1/submissions", body={
        "language": "python", "sourceCode": "print(1)\\n",
    })
    expect(status, 401, "DSA code submission requires authentication")
    status, _, _ = request("POST", "/api/dsa/exercises/1/attempt", body={"notes": "guest"})
    expect(status, 401, "DSA exercise attempt requires authentication")
    status, _, _ = request("PUT", "/api/dsa/topics/arrays/progress", body={"status": "COMPLETED"})
    expect(status, 401, "DSA progress mutation requires authentication")
    status, _, _ = request("GET", "/api/dsa/exercises/1/solution")
    expect(status, 401, "DSA guided solution requires authentication")
    print("PASS DSA practice and learner data reject unauthenticated requests")

    status, result, _ = request("POST", "/api/auth/login", body={
        "email": ADMIN_EMAIL,
        "password": ADMIN_PASSWORD,
    })
    expect(status, 200, "administrator login for DSA publication review")
    admin_token = result["accessToken"]

    status, topic, _ = request("GET", "/api/dsa/topics/arrays", token=admin_token)
    expect(status, 200, "authenticated DSA topic outline")
    if topic.get("lesson") or topic.get("exercises") or topic.get("interviewQuestions") or topic.get("implementations") or topic.get("sources"):
        raise AssertionError("Unreviewed DSA draft content leaked through the learner API")
    print("PASS authenticated DSA catalog hides unpublished lessons and exercises")

    status, review, _ = request("GET", "/api/admin/dsa/topics/arrays/review", token=admin_token)
    expect(status, 200, "administrator DSA draft review preview")
    if not review.get("lesson") or len(review.get("exercises", [])) != 2 or len(review.get("interviewQuestions", [])) != 1:
        raise AssertionError("DSA admin review preview is missing its draft teaching resources")
    sources = review.get("sources", [])
    if len(sources) != 1 or sources[0].get("sourceReviewStatus") != "PENDING":
        raise AssertionError("DSA source review did not start in PENDING state")
    implementations = review.get("implementations", [])
    if len(implementations) != 4 or any(item.get("status") != "DRAFT" for item in implementations):
        raise AssertionError("The four language fixtures must remain unpublished DRAFT records")

    status, payload, _ = request("POST", "/api/admin/dsa/topics/arrays/publish", token=admin_token)
    expect(status, 409, "DSA publication is blocked before source and editorial review")

    source = sources[0]
    status, _, _ = request("POST", f"/api/admin/dsa/topics/arrays/sources/{source['id']}/review", token=admin_token, body={
        "exactSection": "Array-based lists — indexed access and insertion costs",
        "reviewNotes": "CI fixture verifies the required administrator source-review audit transition.",
    })
    expect(status, 204, "DSA source review and reviewer audit")

    lesson = review["lesson"]
    status, _, _ = request("POST", f"/api/admin/dsa/topics/arrays/resources/LESSON/{lesson['id']}/editorial-review", token=admin_token, body={
        "decision": "APPROVE", "reviewNotes": "CI fixture validates the editorial approval gate and recorded reviewer identity.",
    })
    expect(status, 204, "DSA lesson editorial review")
    for exercise in review["exercises"]:
        status, _, _ = request("POST", f"/api/admin/dsa/topics/arrays/resources/EXERCISE/{exercise['id']}/editorial-review", token=admin_token, body={
            "decision": "APPROVE", "reviewNotes": "CI fixture validates exercise editorial review and publication gating.",
        })
        expect(status, 204, f"DSA exercise editorial review {exercise['id']}")
    for question in review["interviewQuestions"]:
        status, _, _ = request("POST", f"/api/admin/dsa/topics/arrays/resources/INTERVIEW/{question['id']}/editorial-review", token=admin_token, body={
            "decision": "APPROVE", "reviewNotes": "CI fixture validates interview editorial review and publication gating.",
        })
        expect(status, 204, f"DSA interview editorial review {question['id']}")

    status, published, _ = request("POST", "/api/admin/dsa/topics/arrays/publish", token=admin_token)
    expect(status, 200, "DSA publication after all review gates pass")
    if (published.get("lessonsPublished") != 1 or published.get("exercisesPublished") != 2
            or published.get("interviewQuestionsPublished") != 1 or published.get("codeImplementationsPublished") != 0):
        raise AssertionError(f"Unexpected DSA publication counts: {published!r}")

    status, learner_topic, _ = request("GET", "/api/dsa/topics/arrays", token=admin_token)
    expect(status, 200, "published DSA content becomes visible to authenticated learner")
    if not learner_topic.get("lesson") or len(learner_topic.get("exercises", [])) != 2 or len(learner_topic.get("interviewQuestions", [])) != 1:
        raise AssertionError("Reviewed DSA teaching resources did not become visible")
    if learner_topic.get("implementations"):
        raise AssertionError("Local test evidence must not publish DSA language implementations")
    print("PASS DSA source review and editorial publication gates")

    exercise_id = int(learner_topic["exercises"][0]["id"])

    # The judge remains independently gated: admin-reviewed public and hidden cases
    # are required, but learner submissions must fail closed while no trusted runner is configured.
    judge_path = f"/api/admin/dsa/exercises/{exercise_id}/judge"
    status, judge_admin, _ = request("PUT", f"{judge_path}/config", token=admin_token, body={
        "inputContract": "First line: positive integer n. Second line: n signed 32-bit integers.",
        "outputContract": "Print the maximum integer followed by one newline.",
        "supportedLanguages": ["python", "java", "cpp", "javascript"],
        "timeLimitMs": 2000,
        "memoryLimitMb": 128,
    })
    expect(status, 200, "admin saves DSA judge I/O contract as draft")
    judge_cases = [
        {"title": "Visible sample — mixed values", "stdin": "4\n8 3 11 5\n", "expectedStdout": "11\n", "hidden": False, "sortOrder": 1},
        {"title": "Visible sample — negative value", "stdin": "1\n-7\n", "expectedStdout": "-7\n", "hidden": False, "sortOrder": 2},
    ]
    status, import_result, _ = request("POST", f"{judge_path}/test-cases/import", token=admin_token, body={"testCases": judge_cases})
    expect(status, 200, "admin bulk-imports bounded DSA testcase drafts")
    existing_testcase_ids = {
        str(row.get("id")) for row in judge_admin.get("testCases", [])
    }
    imported_cases = import_result.get("testCases", [])
    newly_imported_cases = [
        row for row in imported_cases if str(row.get("id")) not in existing_testcase_ids
    ]
    if (len(newly_imported_cases) != len(judge_cases)
            or any(row.get("status") != "DRAFT" for row in newly_imported_cases)):
        imported_statuses = [row.get("status") for row in newly_imported_cases]
        raise AssertionError(
            "Bulk-imported judge testcases were not retained as DRAFT "
            f"(expected {len(judge_cases)} new rows; received {len(newly_imported_cases)}; "
            f"statuses={imported_statuses!r})"
        )
    print("PASS DSA judge bulk import: all imported rows remain DRAFT until individual review")

    status, normal_user, _ = request("POST", "/api/auth/register", body={
        "displayName": "Codivara Judge Non-Admin",
        "email": f"codivara-judge-nonadmin-{SUFFIX}@example.invalid",
        "password": "CI-User-Password#2026",
    })
    expect(status, 200, "non-admin user registration for judge authorization check")
    status, _, _ = request("GET", judge_path, token=normal_user["accessToken"])
    expect(status, 403, "non-admin cannot read administrator judge inventory")

    hidden_case = {
        "title": f"CI_SECRET_HIDDEN_{SUFFIX}",
        "stdin": "5\n-987654321 0 987654321 1234567890 -1234567890\n",
        "expectedStdout": "1234567890\n",
        "hidden": True,
        "sortOrder": 3,
    }
    judge_cases.append(hidden_case)
    created_cases = imported_cases
    status, created_case, _ = request("POST", f"{judge_path}/test-cases", token=admin_token, body=judge_cases[-1])
    expect(status, 201, "admin creates hidden DSA testcase draft")
    created_cases.append(created_case)
    for index, created_case in enumerate(created_cases, start=1):
        if created_case.get("status") != "DRAFT":
            raise AssertionError("New testcase became approved before administrator review")
        status, _, _ = request("POST", f"{judge_path}/test-cases/{created_case['id']}/review", token=admin_token, body={
            "decision": "APPROVE",
            "reviewNotes": "CI fixture reviewed testcase input, expected output and visibility classification.",
        })
        expect(status, 204, f"admin individually approves DSA testcase {index}")
    status, judge_admin, _ = request("POST", f"{judge_path}/review", token=admin_token, body={
        "decision": "READY",
        "reviewNotes": "CI fixture verifies the judge contract, approved public examples and hidden test gate.",
    })
    expect(status, 200, "admin activates DSA judge after required testcase review")
    status, _, _ = request("GET", f"/api/dsa/exercises/{exercise_id}/judge-config")
    expect(status, 401, "unauthenticated user cannot view reviewed judge contract")
    status, public_judge, _ = request("GET", f"/api/dsa/exercises/{exercise_id}/judge-config", token=admin_token)
    expect(status, 200, "authenticated learner can view reviewed public judge contract")
    expected_public_samples = {
        (row.get("title"), row.get("stdin"), row.get("expectedStdout"))
        for row in created_cases if not row.get("hidden")
    }
    actual_public_samples = {
        (row.get("title"), row.get("stdin"), row.get("expectedStdout"))
        for row in public_judge.get("sampleCases", [])
    }
    serialized_public_judge = json.dumps(public_judge)
    if expected_public_samples != actual_public_samples:
        raise AssertionError(
            "Public judge configuration must contain exactly the approved non-hidden testcase inventory "
            f"(expected {len(expected_public_samples)} visible cases; received {len(actual_public_samples)})."
        )
    if hidden_case["title"] in serialized_public_judge or hidden_case["stdin"] in serialized_public_judge:
        raise AssertionError("Hidden DSA testcase title or input leaked through the public judge configuration")
    status, _, _ = request("POST", f"/api/dsa/exercises/{exercise_id}/submissions", body={
        "language": "python", "sourceCode": "print(max([8, 3, 11, 5]))\\n",
    })
    expect(status, 401, "unauthenticated code submission is rejected before runner access")
    status, _, _ = request("POST", f"/api/dsa/exercises/{exercise_id}/submissions", token=admin_token, body={
        "language": "python", "sourceCode": "print(max([8, 3, 11, 5]))\\n",
    })
    expect(status, 503, "authenticated DSA judge fails closed when trusted runner is not configured")
    status, _, _ = request("GET", "/api/dsa/submissions/nonexistent", token=None)
    expect(status, 401, "DSA submission history requires authentication")

    # Insert only non-sensitive synthetic history rows to prove account ownership and
    # hidden-result privacy independently of the intentionally disabled execution runner.
    status, owner_profile, _ = request("GET", "/api/auth/me", token=admin_token)
    expect(status, 200, "owner identity for submission-history isolation fixture")
    owner_id = int(owner_profile["id"])
    public_id = f"ci-{RUN_ID}-{RUN_ATTEMPT}-dsa-history-00000000"[:36]
    safe_email = sql_string(ADMIN_EMAIL)
    visible_case_id = mysql_scalar(
        f"SELECT id FROM dsa_exercise_test_cases WHERE exercise_id={exercise_id} AND is_hidden=0 ORDER BY id LIMIT 1"
    )
    hidden_case_id = mysql_scalar(
        f"SELECT id FROM dsa_exercise_test_cases WHERE exercise_id={exercise_id} AND is_hidden=1 ORDER BY id LIMIT 1"
    )
    if not visible_case_id or not hidden_case_id:
        raise AssertionError("CI judge fixture lacks public or hidden testcase rows")
    mysql(
        "INSERT INTO dsa_code_submissions(public_id,user_id,exercise_id,language_slug,code_sha256,verdict,"
        "total_test_cases,passed_test_cases,visible_test_cases,visible_passed_test_cases,total_execution_time_ms,peak_memory_mb,finished_at) "
        f"VALUES({sql_string(public_id)},{owner_id},{exercise_id},'python',REPEAT('a',64),'WRONG_ANSWER',2,1,1,1,12,12.5,CURRENT_TIMESTAMP(6))"
    )
    submission_pk = mysql_scalar(f"SELECT id FROM dsa_code_submissions WHERE public_id={sql_string(public_id)}")
    mysql(
        "INSERT INTO dsa_code_submission_test_results(submission_id,test_case_id,test_case_title,verdict,execution_time_ms,memory_mb,actual_stdout,failure_message,is_hidden) VALUES "
        f"({int(submission_pk)},{int(visible_case_id)},'Visible sample snapshot','ACCEPTED',5,8,CONCAT('11',CHAR(10)),NULL,FALSE),"
        f"({int(submission_pk)},{int(hidden_case_id)},'SECRET_HIDDEN_TITLE','WRONG_ANSWER',7,9,NULL,'SECRET_HIDDEN_FAILURE',TRUE)"
    )
    status, own_history, _ = request("GET", f"/api/dsa/submissions/{public_id}", token=admin_token)
    expect(status, 200, "owner can retrieve own code submission history")
    history_json = json.dumps(own_history)
    if "SECRET_HIDDEN" in history_json or len(own_history.get("visibleResults", [])) != 1 or not own_history.get("hasHiddenTests"):
        raise AssertionError("Hidden testcase metadata or result leaked into owner submission history")
    status, _, _ = request("GET", f"/api/dsa/submissions/{public_id}", token=normal_user["accessToken"])
    expect(status, 404, "another account cannot retrieve submission history by public ID")
    status, other_history, _ = request("GET", f"/api/dsa/exercises/{exercise_id}/submissions", token=normal_user["accessToken"])
    expect(status, 200, "other account can query only its own exercise history")
    if any(row.get("submissionId") == public_id for row in other_history):
        raise AssertionError("Another account's submission appeared in exercise history")
    print("PASS DSA submission history is account-scoped and excludes hidden testcase details")
    print("PASS DSA online-judge review gates and hidden-test privacy")

    status, _, _ = request("POST", f"/api/dsa/exercises/{exercise_id}/attempt", token=admin_token, body={"notes": "Integration fixture attempt."})
    expect(status, 204, "DSA user-scoped self-reported exercise attempt")
    status, solution, _ = request("GET", f"/api/dsa/exercises/{exercise_id}/solution", token=admin_token)
    expect(status, 200, "DSA guided solution is available after an attempt")
    if not solution.get("solutionMarkdown"):
        raise AssertionError("DSA guided solution was empty after an attempt")

    status, _, _ = request("PUT", "/api/dsa/topics/arrays/progress", token=admin_token, body={"status": "COMPLETED"})
    expect(status, 204, "DSA topic progress update")
    status, progress, _ = request("GET", "/api/dsa/progress", token=admin_token)
    expect(status, 200, "DSA learner progress endpoint")
    completed_record = next((item for item in progress if item.get("topicSlug") == "arrays"), None)
    if not completed_record or completed_record.get("status") != "COMPLETED" or not completed_record.get("lessonCompleted"):
        raise AssertionError("DSA completed topic progress was not stored consistently")
    status, _, _ = request("PUT", "/api/dsa/topics/arrays/progress", token=admin_token, body={"status": "IN_PROGRESS"})
    expect(status, 204, "DSA topic progress can return to in-progress")
    status, progress, _ = request("GET", "/api/dsa/progress", token=admin_token)
    expect(status, 200, "DSA updated learner progress endpoint")
    reset_record = next((item for item in progress if item.get("topicSlug") == "arrays"), None)
    if not reset_record or reset_record.get("status") != "IN_PROGRESS" or reset_record.get("lessonCompleted"):
        raise AssertionError("DSA progress reset left a contradictory completion flag")

    status, search, _ = request("GET", "/api/search?q=arrays&type=DSA", token=admin_token)
    expect(status, 200, "universal search includes DSA topics")
    if not any(item.get("type") == "DSA_TOPIC" and item.get("url") == "/dsa/arrays" for item in search.get("results", [])):
        raise AssertionError("Universal search did not return the DSA arrays topic")

    other_email = f"codivara-dsa-isolation-{SUFFIX}@example.invalid"
    status, other_user, _ = request("POST", "/api/auth/register", body={
        "displayName": "Codivara DSA Isolation",
        "email": other_email,
        "password": "CI-User-Password#2026",
    })
    expect(status, 200, "second user registration for DSA progress isolation")
    status, other_progress, _ = request("GET", "/api/dsa/progress", token=other_user["accessToken"])
    expect(status, 200, "second user's DSA progress endpoint")
    if any(item.get("topicSlug") == "arrays" for item in other_progress):
        raise AssertionError("DSA progress leaked across user accounts")
    status, other_attempts, _ = request("GET", "/api/dsa/topics/arrays/exercise-attempts", token=other_user["accessToken"])
    expect(status, 200, "second user's DSA exercise-attempt endpoint")
    other_users_exercise = next(
        (row for row in other_attempts if int(row.get("exerciseId", -1)) == int(exercise_id)), None
    )
    if other_users_exercise is None:
        raise AssertionError("Second user's exercise-attempt view omitted a published exercise")
    leaked_activity = [
        row for row in other_attempts
        if int(row.get("attemptCount") or 0) > 0
        or row.get("lastAttemptAt") is not None
        or row.get("attemptStatus") is not None
        or int(row.get("judgeSubmissionCount") or 0) > 0
        or int(row.get("acceptedSubmissionCount") or 0) > 0
        or row.get("latestJudgeVerdict") is not None
        or row.get("latestJudgeAt") is not None
    ]
    if leaked_activity:
        raise AssertionError("DSA exercise attempts or submission aggregates leaked across user accounts")
    print("PASS DSA progress and self-reported attempts are account-scoped")


def main() -> None:
    wait_for_services()
    assert_security_headers()
    auth_and_database_authorization()
    content_review_and_search()
    dsa_learning_and_progress()
    print("\nCodivara Docker integration checks completed successfully.")


if __name__ == "__main__":
    main()
