#!/usr/bin/env python3
"""Ensure the stateless Bearer-token API does not enable credentialed CORS."""
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[1]
SECURITY = (ROOT / "backend/src/main/java/com/backendatlas/config/SecurityConfig.java").read_text(encoding="utf-8")
FILTER = (ROOT / "backend/src/main/java/com/backendatlas/security/JwtAuthenticationFilter.java").read_text(encoding="utf-8")
FRONTEND = ROOT / "frontend/src"
source_files = [p for p in FRONTEND.rglob("*") if p.is_file() and p.suffix in {".ts", ".tsx", ".js", ".jsx"}]
frontend_text = "\n".join(p.read_text(encoding="utf-8") for p in source_files)
checks = [
    ("CORS credentials are disabled", "config.setAllowCredentials(false)" in SECURITY and "config.setAllowCredentials(true)" not in SECURITY),
    ("API remains stateless", "SessionCreationPolicy.STATELESS" in SECURITY),
    ("JWT authentication uses Authorization Bearer header", 'getHeader("Authorization")' in FILTER and 'startsWith("Bearer ")' in FILTER),
    ("Authorization header remains explicitly allowed by CORS", 'List.of("Authorization", "Content-Type", "Accept")' in SECURITY),
    ("frontend does not opt into cookie credentials", "withCredentials: true" not in frontend_text and "credentials: \"include\"" not in frontend_text and "credentials: 'include'" not in frontend_text),
    ("CORS still allows explicit origins and bounded methods", "setAllowedOrigins" in SECURITY and "setAllowedMethods" in SECURITY),
]
failed=[]
for label, passed in checks:
    print(("PASS" if passed else "FAIL") + " — " + label)
    if not passed: failed.append(label)
print(f"\nCORS credential-mode contracts: {len(checks)-len(failed)}/{len(checks)} passed; {len(failed)} failed.")
if failed: sys.exit(1)
print("Static source inspection only; browser preflight and authenticated API integration remain external checks.")
