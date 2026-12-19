# JWT authentication and session security audit

**Status:** IMPLEMENTED — LOCAL VERIFICATION PENDING  
**Branch:** `production/readiness-hardening`

## Scope completed

1. **JWT issuance and validation**
   - HS256 remains the only accepted algorithm; signature comparison remains constant-time.
   - Signing keys must contain at least 32 UTF-8 bytes.
   - Access-token lifetime remains configurable but is capped at 24 hours (current default: 12 hours).
   - Subject, positive account ID, issue time, expiry, optional not-before time, role-claim shape and the new non-negative session-version claim are validated.
   - Tokens without a session-version claim are rejected. Deploying this migration intentionally requires existing users to sign in again.

2. **Authorization and role enforcement**
   - The JWT role claim is informational only.
   - Every request resolves account enabled state, email identity, current role and session version from MySQL.
   - Only the database roles `USER` and `ADMIN` are accepted; unknown roles fail closed.
   - Admin APIs and operational metrics remain server-side `ROLE_ADMIN` boundaries. Frontend route guards are not treated as security controls.

3. **Token handling**
   - The API remains stateless Bearer-token authentication; cookies and credentialed CORS were not introduced.
   - The frontend continues to store the access token and cached identity in localStorage. This remains an XSS-sensitive trade-off and requires a strong CSP, output encoding and dependency hygiene. This change does not claim to solve browser-side token theft.

4. **Logout and revocation**
   - Additive Flyway migration V48 adds `app_users.token_version`, defaulting existing accounts to zero.
   - Every newly issued access token contains the account's current `ver` claim.
   - Authenticated `POST /api/auth/logout` atomically increments the account token version. All previously issued tokens for that account, including tokens on other devices, are rejected on their next request.
   - Logout is therefore account-wide, not per-device. There is no refresh-token or individual-device session API in this implementation.
   - The frontend attempts server-side revocation and always clears its local browser session. If the network is unavailable, local sign-out still occurs but server-side revocation cannot be confirmed; the token expires normally.

5. **Regression coverage prepared**
   - JWT claim/version validation, expired/future/overlong token rejection, current database role, disabled accounts, identity mismatch, stale session-version rejection and logout version increment are covered by test updates.
   - Tests have intentionally **not** been executed in this change batch, at the user's request. Run the full verification suite locally after the five audit areas are complete.

## Deployment and compatibility notes

- V48 is additive and does not alter historical migrations. Apply Flyway migrations before serving traffic with the updated application.
- Existing access tokens do not contain `ver` and will be rejected after rollout. Users must authenticate again.
- Ensure all application instances use the same JWT signing secret and the same MySQL database. Do not introduce an in-memory-only revocation store.
- The version check adds a database account lookup to each authenticated request; this is consistent with the existing filter, which already loads the account on every request.
- No production deployment, database migration execution, live endpoint check, or security certification is claimed.

## Verification state

**NOT RUN:** Maven tests, frontend tests, typecheck, build, Flyway migration, HTTP integration tests and live logout/revocation checks. The user will run the consolidated verification on their Windows machine.
