@echo off
setlocal
set "ROOT=%~dp0"
rem Tylko 127.0.0.1. Nie dodawaj --host i nie kieruj tu Cloudflare Tunnel.
start "Admin API" cmd /k "cd /d ""%ROOT%backend"" && (if exist venv\Scripts\activate.bat call venv\Scripts\activate.bat) && (if exist .venv\Scripts\activate.bat call .venv\Scripts\activate.bat) && python -m uvicorn admin_main:app --host 127.0.0.1 --port 8001 --no-proxy-headers --no-server-header --limit-concurrency 20"
cd /d "%ROOT%caffenacci.admin"
call npm.cmd run build
if errorlevel 1 (
    echo ERROR: build panelu admina nie powiodl sie.
    pause
    exit /b 1
)
call npm.cmd run preview -- --open
