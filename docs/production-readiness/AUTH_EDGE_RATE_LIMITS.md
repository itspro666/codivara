# Authentication edge rate-limit change — 2026-11-26

## Change

The production host Nginx example now applies per-client-IP limits to the two public authentication endpoints:

- POST /api/auth/login: 10 requests/minute, burst 10, nodelay.
- POST /api/auth/register: 1 request/minute, burst 2, nodelay.
- Excess requests return JSON HTTP 429, Retry-After: 60 and Cache-Control: no-store.
- The public host proxy overwrites X-Forwarded-For with $remote_addr, so the limiter keys on the real client IP at the Internet-facing proxy.
- Limits are IP-based, not email/account-based, to avoid trivial account lockout. Shared NAT users may share a bucket.
- The rate zones are declared in a separate file that must be installed in Nginx http context, typically /etc/nginx/conf.d/.

## Verification status

This is a configuration/source change only. Static contract checks were added to the existing CI validator. No Nginx syntax check, live 429 exercise, production host install, or hosted CI execution has yet been observed. Do not call this operational until the host installs both files, nginx -t passes, and requests through the real public hostname demonstrate expected 429 responses.

This is an edge control, not application-level distributed rate limiting. Distributed bot attacks still require upstream WAF/bot controls and monitoring. Direct development endpoints are not protected by this host configuration.
