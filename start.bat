@echo off
cd /d "%~dp0"
if not exist backend\main.py goto wrong
if not exist frontend\dev_server.py goto wrong
if not exist .venv\Scripts\python.exe python -m venv .venv
.venv\Scripts\python.exe -m pip install -q fastapi uvicorn
if errorlevel 1 goto failed
start "Backend - keep open" .venv\Scripts\python.exe -m uvicorn backend.main:app --port 8000
start "" cmd /c "timeout /t 5 >nul & start http://localhost:5500"
.venv\Scripts\python.exe frontend\dev_server.py
goto failed

:wrong
echo Put start.bat in the campus_navigation folder, on the demo branch,
echo with the new frontend folder inside it.

:failed
pause
