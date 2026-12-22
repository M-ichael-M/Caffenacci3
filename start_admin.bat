@echo off
start "Admin API" cmd /k "cd /d %~dp0backend && (if exist venv\Scripts\activate.bat call venv\Scripts\activate.bat) && uvicorn admin_main:app --host 127.0.0.1 --port 8001"
cd /d %~dp0caffenacci.admin
npm run dev -- --open
