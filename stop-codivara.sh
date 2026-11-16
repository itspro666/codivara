#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
echo "Stopping Codivara containers. Persisted volumes are preserved."
docker compose down
