@echo off
setlocal EnableExtensions

rem ============================================================
rem Caffenacci - produkcyjny build i uruchomienie na Windows
rem Frontendy: Vite build + Vite preview (serwuje pliki z dist)
rem Backend: FastAPI/Uvicorn bez --reload
rem ============================================================

set "ROOT=%~dp0"
set "BACKEND=%ROOT%backend"
set "CUSTOMER=%ROOT%caffenacci.customer"
set "COMPANY=%ROOT%caffenacci.company"

if not exist "%BACKEND%\.env" goto missing_env
if not exist "%CUSTOMER%\node_modules" goto missing_customer_deps
if not exist "%COMPANY%\node_modules" goto missing_company_deps

rem Uzyj lokalnego srodowiska Pythona, jesli istnieje.
if exist "%BACKEND%\venv\Scripts\python.exe" set "PATH=%BACKEND%\venv\Scripts;%PATH%"
if not exist "%BACKEND%\venv\Scripts\python.exe" if exist "%BACKEND%\.venv\Scripts\python.exe" set "PATH=%BACKEND%\.venv\Scripts;%PATH%"

where docker >nul 2>&1
if errorlevel 1 goto missing_docker
where npm >nul 2>&1
if errorlevel 1 goto missing_npm
python -c "import fastapi, uvicorn, alembic" >nul 2>&1
if errorlevel 1 goto missing_backend_dependencies

rem Wykryj adres IPv4 interfejsu z domyslna trasa.
for /f "usebackq delims=" %%I in (`powershell -NoProfile -ExecutionPolicy Bypass -Command "$ErrorActionPreference='SilentlyContinue'; $route=Get-NetRoute -DestinationPrefix '0.0.0.0/0' | Sort-Object RouteMetric,InterfaceMetric | Select-Object -First 1; if ($route) { $ip=Get-NetIPAddress -AddressFamily IPv4 -InterfaceIndex $route.InterfaceIndex | Where-Object { $_.IPAddress -notlike '127.*' -and $_.IPAddress -notlike '169.254.*' } | Select-Object -First 1 -ExpandProperty IPAddress }; if ($ip) { Write-Output $ip }"`) do set "LAN_IP=%%I"
if not defined LAN_IP goto missing_lan_ip

rem Keep Vite and API origins aligned with the detected LAN address.
set "VITE_API_URL=http://%LAN_IP%:8000"
set "VITE_COMPANY_URL=http://%LAN_IP%:5173"
set "VITE_CUSTOMER_URL=http://%LAN_IP%:5174"

echo.
echo ============================================================
echo  CAFFENACCI - START PRODUKCYJNY
echo ============================================================
echo Adres LAN: %LAN_IP%
echo.

rem Konfiguracja produkcyjna dla migracji i procesu API.
set "ENV=production"
set "PREVIEW_ALLOW_HTTP_LAN=true"
set "EMAIL_BACKEND=smtp"
set "PUBLIC_SITE_URL=http://%LAN_IP%:5174"
set "COMPANY_APP_URL=http://%LAN_IP%:5173"
set "API_PUBLIC_URL=http://%LAN_IP%:8000"
set "CORS_ORIGINS=http://%LAN_IP%:5173,http://%LAN_IP%:5174"

pushd "%BACKEND%"
python -c "from app.core.config import settings; assert settings.CONTACT_RECIPIENT.strip(), 'Ustaw CONTACT_RECIPIENT w .env'"
if errorlevel 1 (
    popd
    goto invalid_production_config
)
popd
rem Uruchom PostgreSQL.
pushd "%BACKEND%"
echo [1/6] Uruchamianie PostgreSQL...
docker compose -f docker-compose.dev.yml up -d
if errorlevel 1 goto docker_failed

rem Poczekaj maksymalnie 60 sekund na baze.
set /a attempts=0
:wait_database
docker compose -f docker-compose.dev.yml exec -T postgres pg_isready -h 127.0.0.1 -U caffenacci -d caffenacci >nul 2>&1
if not errorlevel 1 goto database_ready
set /a attempts+=1
if %attempts% geq 30 goto database_timeout
timeout /t 2 /nobreak >nul
goto wait_database

:database_ready
echo [2/6] Migracje bazy danych...
python -m alembic upgrade head
if errorlevel 1 goto migration_failed
popd

rem Ustaw zmienne dla trybu production. Pliki production.local maja
rem pierwszenstwo przed .env.local podczas komendy vite build.
echo [3/6] Konfiguracja adresow frontendow...
>"%CUSTOMER%\.env.production.local" echo VITE_API_URL=http://%LAN_IP%:8000
>>"%CUSTOMER%\.env.production.local" echo VITE_COMPANY_URL=http://%LAN_IP%:5173
>>"%CUSTOMER%\.env.production.local" echo VITE_CUSTOMER_URL=http://%LAN_IP%:5174
>"%COMPANY%\.env.production.local" echo VITE_API_URL=http://%LAN_IP%:8000
>>"%COMPANY%\.env.production.local" echo VITE_COMPANY_URL=http://%LAN_IP%:5173
>>"%COMPANY%\.env.production.local" echo VITE_CUSTOMER_URL=http://%LAN_IP%:5174

rem CORS dla adresow, z ktorych beda korzystac przegladarki.
set "CORS_ORIGINS=http://%LAN_IP%:5173,http://%LAN_IP%:5174"

echo [4/6] Budowanie frontendu Customer...
pushd "%CUSTOMER%"
python "%ROOT%Build-FrontendCached.py" "%CD%"
if errorlevel 1 (
    popd
    goto customer_build_failed
)
popd

echo [5/6] Budowanie frontendu Business...
pushd "%COMPANY%"
python "%ROOT%Build-FrontendCached.py" "%CD%"
if errorlevel 1 (
    popd
    goto company_build_failed
)
popd

if not exist "%CUSTOMER%\dist\index.html" goto customer_dist_missing
if not exist "%COMPANY%\dist\index.html" goto company_dist_missing

echo [6/6] Uruchamianie aplikacji...
rem Backend lokalny bez --reload. Jeden worker jest bezpiecznym domyslnym wyborem
rem dla Windows i domowego serwera.
start "Caffenacci API - Production" cmd /k "cd /d ""%BACKEND%"" && set ""CORS_ORIGINS=%CORS_ORIGINS%"" && python -m uvicorn main:app --host 0.0.0.0 --no-proxy-headers --limit-concurrency 100 --port 8000"
powershell -NoProfile -ExecutionPolicy Bypass -Command "& '%ROOT%Test-BackendReady.ps1' -ApiUrl 'http://127.0.0.1:8000' -Origins @('http://%LAN_IP%:5173','http://%LAN_IP%:5174')"
if errorlevel 1 goto api_start_failed

rem Vite preview serwuje zbudowane pliki z katalogu dist.
start "Caffenacci Customer - Production" cmd /k "cd /d ""%CUSTOMER%"" && npm.cmd run preview -- --host 0.0.0.0 --port 5174 --strictPort"
start "Caffenacci Business - Production" cmd /k "cd /d ""%COMPANY%"" && npm.cmd run preview -- --host 0.0.0.0 --port 5173 --strictPort"

echo.
echo ============================================================
echo  CAFFENACCI URUCHOMIONE
echo ============================================================
echo Customer: http://%LAN_IP%:5174
echo Business: http://%LAN_IP%:5173
echo API lokalnie: http://127.0.0.1:8000
echo.
echo Frontendy korzystaja z produkcyjnego buildu w katalogach dist.
echo Aby wdrozyc zmiany w kodzie, uruchom skrypt ponownie.
echo.
echo Uwaga: Vite preview sluzy do podgladu buildu. Do stalej,
echo publicznej produkcji docelowo uzyj np. Nginx/Caddy.
echo ============================================================
pause
exit /b 0

:docker_failed
popd
echo ERROR: Nie udalo sie uruchomic Docker/PostgreSQL.
goto startup_error

:database_timeout
popd
echo ERROR: PostgreSQL nie uruchomil sie w ciagu 60 sekund.
goto startup_error

:migration_failed
popd
echo ERROR: Migracje Alembic nie powiodly sie.
goto startup_error

:customer_build_failed
echo ERROR: npm run build dla Customer zakonczyl sie bledem.
goto startup_error

:company_build_failed
echo ERROR: npm run build dla Business zakonczyl sie bledem.
goto startup_error

:customer_dist_missing
echo ERROR: Brak Customer\dist\index.html po buildzie.
goto startup_error

:company_dist_missing
echo ERROR: Brak Business\dist\index.html po buildzie.
goto startup_error

:invalid_production_config
echo ERROR: Niepoprawna konfiguracja produkcyjna backendu. Sprawdz .env i SMTP.
goto startup_error

:missing_env
echo ERROR: Brak backend\.env.
goto startup_error

:missing_customer_deps
echo ERROR: Brak node_modules w caffenacci.customer. Uruchom npm install.
goto startup_error

:missing_company_deps
echo ERROR: Brak node_modules w caffenacci.company. Uruchom npm install.
goto startup_error

:missing_docker
echo ERROR: Nie znaleziono Docker CLI. Uruchom Docker Desktop.
goto startup_error

:missing_npm
echo ERROR: Nie znaleziono npm w PATH.
goto startup_error

:missing_backend_dependencies
echo ERROR: Brak zaleznosci backendu (fastapi/uvicorn/alembic).
echo Zainstaluj je w backendowym venv z requirements.txt.
goto startup_error

:missing_lan_ip
echo ERROR: Nie udalo sie wykryc adresu IPv4 sieci lokalnej.
goto startup_error

:api_start_failed
echo ERROR: API or CORS is unavailable. Check the Caffenacci API window and backend logs.
goto startup_error
:startup_error
echo.
echo Uruchomienie przerwane. Sprawdz komunikat powyzej.
pause
exit /b 1
