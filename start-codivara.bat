@echo off
setlocal
cd /d "%~dp0"
echo.
echo  Codivara - starting the complete application
echo  ----------------------------------------------
docker info >nul 2>&1
if errorlevel 1 (
  echo Docker is not running or is not installed.
  echo 1. Install Docker Desktop for Windows.
  echo 2. Start Docker Desktop and wait until its engine is running.
  echo 3. Run this file again.
  pause
  exit /b 1
)
echo Building containers and starting MySQL, Redis, Kafka, API and web UI...
docker compose up -d --build
if errorlevel 1 (
  echo.
  echo Docker Compose could not build or start the application.
  docker compose ps
  docker compose logs --tail=60
  echo.
  echo Check Docker Desktop and the troubleshooting section in README.md.
  pause
  exit /b 1
)
echo.
echo Waiting for the API health check...
for /L %%i in (1,1,120) do (
  curl.exe -fsS http://localhost:8085/actuator/health >nul 2>&1
  if not errorlevel 1 goto API_READY
  timeout /t 2 /nobreak >nul
)
echo.
echo The API has not reported healthy yet. Recent backend logs:
docker compose logs --tail=100 backend
echo.
echo Containers are still available. Use view-codivara-logs.bat to inspect more output.
pause
exit /b 1

:API_READY
echo API is healthy. Waiting for the web interface...
for /L %%i in (1,1,30) do (
  curl.exe -fsS http://localhost:3000/healthz >nul 2>&1
  if not errorlevel 1 goto ALL_READY
  timeout /t 2 /nobreak >nul
)
echo.
echo The frontend did not become healthy. Recent frontend logs:
docker compose logs --tail=80 frontend
echo.
pause
exit /b 1

:ALL_READY
echo.
echo Codivara is ready.
echo Web application: http://localhost:3000
echo API health:      http://localhost:8085/actuator/health
echo.
start "" http://localhost:3000
pause
endlocal
