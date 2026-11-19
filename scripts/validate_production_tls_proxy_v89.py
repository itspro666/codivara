#!/usr/bin/env python3
"""Static contracts for the documented host TLS proxy and forwarded scheme."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
proxy = (ROOT / "deploy/nginx/codivara.conf.example").read_text(encoding="utf-8")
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
    "forwarded client IP is overwritten at trust boundary": "proxy_set_header X-Forwarded-For $remote_addr;" in proxy,
    "upstream Host is pinned to configured server name": "proxy_set_header Host $server_name;" in proxy,
    "forwarded host is pinned to configured server name": "proxy_set_header X-Forwarded-Host $server_name;" in proxy,
    "forwarded scheme is explicitly HTTPS": "proxy_set_header X-Forwarded-Proto https;" in proxy,
    "frontend preserves forwarded public scheme": "proxy_set_header X-Forwarded-Proto $http_x_forwarded_proto;" in frontend,
    "production frontend binding remains loopback-only": 'ports: !override ["127.0.0.1:3000:8080"]' in compose,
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
