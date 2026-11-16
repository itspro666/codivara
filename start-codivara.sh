#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
if ! docker info >/dev/null 2>&1; then
  echo "Docker Desktop is not running. Start it, then run this script again." >&2
  exit 1
fi
docker compose up -d --build
echo "Waiting for Codivara API health..."
for _ in $(seq 1 90); do
  if curl -fsS http://localhost:8085/actuator/health >/dev/null 2>&1; then
    echo "Codivara is ready: http://localhost:3000"
    echo "API health: http://localhost:8085/actuator/health"
    exit 0
  fi
  sleep 2
done
echo "API did not become healthy. Recent logs:" >&2
docker compose logs --tail=100 backend >&2
exit 1
