#!/usr/bin/env python3
"""Static contracts for the documented host TLS proxy and forwarded scheme."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
proxy = (ROOT / "deploy/nginx/codivara.conf.example").read_text(encoding="utf-8")
rate_limits = (ROOT / "deploy/nginx/codivara-rate-limits.conf.example").read_text(encoding="utf-8")
frontend = (ROOT / "frontend/nginx.conf").read_text(encoding="utf-8")
compose = (ROOT / "docker-compose.production.yml").read_text(encoding="utf-8")
docs = (ROOT / "docs/PRODUCTION_DEPLOYMENT_NETWORK.md").read_text(encoding="utf-8")
workflow = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")

checks = {
    "public HTTP redirects to canonical configured host": "return 301 https://$server_name$request_uri;" in proxy,
    "TLS listener is configured": "listen 443 ssl;" in proxy,
    "TLS 1.2 and 1.3 only": "ssl_protocols TLSv1.2 TLSv1.3;" in proxy,
    "certificate and key are external host paths": "ssl_certificate     /etc/letsencrypt/" in proxy and "ssl_certificate_key /etc/letsencrypt/" in proxy,
    "proxy upstream is loopback frontend only": "proxy_pass http://127.0.0.1:3000;" in proxy,
    "forwarded client IP is overwritten at trust boundary": proxy.count("proxy_set_header X-Forwarded-For $remote_addr;") >= 3,
    "upstream Host is pinned to configured server name": "proxy_set_header Host $server_name;" in proxy,
    "forwarded host is pinned to configured server name": "proxy_set_header X-Forwarded-Host $server_name;" in proxy,
    "forwarded scheme is explicitly HTTPS": "proxy_set_header X-Forwarded-Proto https;" in proxy,
    "frontend preserves forwarded public scheme": "proxy_set_header X-Forwarded-Proto $http_x_forwarded_proto;" in frontend,
    "frontend documentation does not claim an absent forwarded scheme is synthesized": "it is not synthesized here" in frontend and "fall back to the" not in frontend,
    "login rate-limit zone is keyed by binary client IP": "limit_req_zone $binary_remote_addr zone=codivara_auth_login:10m rate=10r/m;" in rate_limits,
    "registration rate-limit zone is keyed by binary client IP": "limit_req_zone $binary_remote_addr zone=codivara_auth_register:10m rate=1r/m;" in rate_limits,
    "login endpoint applies its edge rate-limit zone": "location = /api/auth/login" in proxy and "limit_req zone=codivara_auth_login burst=10 nodelay;" in proxy,
    "registration endpoint applies its edge rate-limit zone": "location = /api/auth/register" in proxy and "limit_req zone=codivara_auth_register burst=2 nodelay;" in proxy,
    "both auth endpoints return JSON 429 with retry guidance": proxy.count("return 429 '{\"status\":429") == 2 and proxy.count('add_header Retry-After "60" always;') == 2,
    "both named 429 responses preserve browser security headers": proxy.count('add_header Strict-Transport-Security "max-age=31536000" always;') == 3 and proxy.count('add_header X-Content-Type-Options "nosniff" always;') == 2 and proxy.count('add_header X-Frame-Options "DENY" always;') == 2 and proxy.count('add_header Referrer-Policy "strict-origin-when-cross-origin" always;') == 2,
    "production frontend binding remains loopback-only": 'ports: !override ["127.0.0.1:3000:8080"]' in compose,
    "deployment docs match the production frontend container port": "127.0.0.1:3000:8080 is published" in docs,
    "deployment docs disclose single-instance non-HA topology": "single-host, single-instance deployment" in docs and "Do not describe this Compose topology as highly available." in docs,
    "deployment docs install rate zones at Nginx http scope": "directives must be loaded at http scope" in docs,
    "deployment docs describe IP-based rather than account lockout limits": "rather than account-based" in docs,
    "deployment docs cover public port restrictions": "Do not expose Docker daemon, database, Redis, Kafka, backend or port 3000 publicly." in docs,
    "deployment docs retain runner and publication gates": "Keep the public runner and judge disabled and all 540 learning records DRAFT / NOT_PUBLISHED" in docs,
    "CI invokes this validator": "validate_production_tls_proxy_v89.py" in workflow,
}

failed = [name for name, ok in checks.items() if not ok]
for name, ok in checks.items():
    print(f"{'PASS' if ok else 'FAIL'}: {name}")
print(f"\n{len(checks) - len(failed)}/{len(checks)} production TLS proxy contracts passed")
if failed:
    sys.exit(1)
