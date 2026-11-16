@echo off
setlocal
cd /d "%~dp0"
echo Stopping Codivara containers (database volumes are preserved)...
docker compose down
if errorlevel 1 pause
endlocal
