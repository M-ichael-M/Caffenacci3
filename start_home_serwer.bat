@echo off
setlocal EnableExtensions

set "ROOT=%~dp0"
set "BACKEND=%ROOT%backend"
set "CUSTOMER=%ROOT%caffenacci.customer"
set "COMPANY=%ROOT%caffenacci.company"

if not exist "%BACKEND%\.env" goto missing_env
if not exist "%CUSTOMER%\node_modules" goto missing_customer_deps
if not exist "%COMPANY%\node_modules" goto missing_company_deps

if exist "%BACKEND%\venv\Scripts\python.exe" set "PATH=%BACKEND%\venv\Scripts;%PATH%"
if not exist "%BACKEND%\venv\Scripts\python.exe" if exist "%BACKEND%\.venv\Scripts\python.exe" set "PATH=%BACKEND%\.venv\Scripts;%PATH%"

where docker >nul 2>&1
if errorlevel 1 goto missing_docker
where alembic >nul 2>&1
if errorlevel 1 goto missing_python_commands
where uvicorn >nul 2>&1
if errorlevel 1 goto missing_python_commands
where npm >nul 2>&1
if errorlevel 1 goto missing_npm

python -c "import babel" >nul 2>&1
if errorlevel 1 goto missing_backend_dependencies

rem Wybierz lokalny adres IPv4 wedlug domyslnej trasy (preferuje Wi-Fi).
for /f "usebackq delims=" %%I in (`powershell -NoProfile -ExecutionPolicy Bypass -Command "$ErrorActionPreference='SilentlyContinue'; $route=Get-NetRoute -DestinationPrefix '0.0.0.0/0' | Sort-Object RouteMetric,InterfaceMetric | Select-Object -First 1; if ($route) { $ip=Get-NetIPAddress -AddressFamily IPv4 -InterfaceIndex $route.InterfaceIndex | Where-Object { $_.IPAddress -notlike '127.*' -and $_.IPAddress -notlike '169.254.*' } | Select-Object -First 1 -ExpandProperty IPAddress }; if (-not $ip) { $ip=Get-NetIPAddress -AddressFamily IPv4 | Where-Object { $_.IPAddress -like '192.168.*' -or $_.IPAddress -like '10.*' -or $_.IPAddress -like '172.16.*' -or $_.IPAddress -like '172.17.*' -or $_.IPAddress -like '172.18.*' -or $_.IPAddress -like '172.19.*' -or $_.IPAddress -like '172.2*.*' -or $_.IPAddress -like '172.30.*' -or $_.IPAddress -like '172.31.*' } | Select-Object -First 1 -ExpandProperty IPAddress }; if ($ip) { Write-Output $ip }"`) do set "LAN_IP=%%I"
if not defined LAN_IP goto missing_lan_ip

rem Keep Vite and API origins aligned with the detected LAN address.
set "VITE_API_URL=http://%LAN_IP%:8000"
set "VITE_COMPANY_URL=http://%LAN_IP%:5173"
set "VITE_CUSTOMER_URL=http://%LAN_IP%:5174"

pushd "%BACKEND%"
echo Starting PostgreSQL...
docker compose -f docker-compose.dev.yml up -d
if errorlevel 1 goto docker_failed

set /a attempts=0
:wait_database
docker compose -f docker-compose.dev.yml exec -T postgres pg_isready -h 127.0.0.1 -U caffenacci -d caffenacci >nul 2>&1
if not errorlevel 1 goto database_ready
set /a attempts+=1
if %attempts% geq 30 goto database_timeout
timeout /t 2 /nobreak >nul
goto wait_database

:database_ready
echo Applying Alembic migrations...
alembic upgrade head
if errorlevel 1 goto migration_failed
popd

rem Vite .env files override inherited environment variables; .env.local wins.
>"%CUSTOMER%\.env.local" echo VITE_API_URL=http://%LAN_IP%:8000
>>"%CUSTOMER%\.env.local" echo VITE_COMPANY_URL=http://%LAN_IP%:5173
>>"%CUSTOMER%\.env.local" echo VITE_CUSTOMER_URL=http://%LAN_IP%:5174
>"%COMPANY%\.env.local" echo VITE_API_URL=http://%LAN_IP%:8000
>>"%COMPANY%\.env.local" echo VITE_COMPANY_URL=http://%LAN_IP%:5173
>>"%COMPANY%\.env.local" echo VITE_CUSTOMER_URL=http://%LAN_IP%:5174

rem Zezwol na zapytania z domowych frontendow w trybie developerskim.
set "CORS_ORIGINS=http://%LAN_IP%:5173,http://%LAN_IP%:5174"

start "Caffenacci API - Wi-Fi" cmd /k "cd /d ""%BACKEND%"" && python -m uvicorn main:app --host 0.0.0.0 --no-proxy-headers --limit-concurrency 100 --port 8000"
powershell -NoProfile -ExecutionPolicy Bypass -Command "& '%ROOT%Test-BackendReady.ps1' -ApiUrl 'http://127.0.0.1:8000' -Origins @('http://%LAN_IP%:5173','http://%LAN_IP%:5174')"
if errorlevel 1 goto api_start_failed
start "Caffenacci Customer - Wi-Fi" cmd /k "cd /d ""%CUSTOMER%"" && npm run dev -- --host 0.0.0.0 --port 5174 --strictPort"
start "Caffenacci Business - Wi-Fi" cmd /k "cd /d ""%COMPANY%"" && npm run dev -- --host 0.0.0.0 --port 5173 --strictPort"

echo.
echo Telefon w tej samej sieci Wi-Fi:
echo Customer: http://%LAN_IP%:5174
echo Business: http://%LAN_IP%:5173
echo API:      http://%LAN_IP%:8000/docs
echo.
echo Jesli Windows Firewall zapyta o dostep, zezwol na sieci prywatnej.
pause
exit /b 0

:docker_failed
popd
echo ERROR: Docker/PostgreSQL failed to start. Check that Docker Desktop is running.
goto startup_error

:database_timeout
popd
echo ERROR: PostgreSQL did not become ready within 60 seconds.
goto startup_error

:migration_failed
popd
echo ERROR: alembic upgrade head failed. Check the backend terminal output.
goto startup_error

:missing_env
echo ERROR: Missing backend\.env. Create it from backend\.env.example first.
goto startup_error

:missing_customer_deps
echo ERROR: Customer dependencies are missing. Run npm install in caffenacci.customer.
goto startup_error

:missing_company_deps
echo ERROR: Business dependencies are missing. Run npm install in caffenacci.company.
goto startup_error

:missing_docker
echo ERROR: Docker CLI was not found. Install/start Docker Desktop.
goto startup_error

:missing_python_commands
echo ERROR: alembic or uvicorn was not found on PATH.
goto startup_error

:missing_backend_dependencies
echo ERROR: Backend dependencies are missing from the selected Python environment.
echo Run: cd backend ^&^& venv\Scripts\python.exe -m pip install -r requirements.txt
goto startup_error

:missing_npm
echo ERROR: npm was not found on PATH.
goto startup_error

:missing_lan_ip
echo ERROR: Nie udalo sie wykryc adresu IPv4 dla sieci lokalnej.
echo Sprawdz polaczenie Wi-Fi i uruchom skrypt ponownie.
goto startup_error

:api_start_failed
echo ERROR: API or CORS is unavailable. Check the Caffenacci API window and backend logs.
goto startup_error
:startup_error
pause
exit /b 1
