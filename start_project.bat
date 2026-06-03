@echo off
REM Start both the WAIS backend and frontend servers, then open the browser.
cd /d "%~dp0"
echo Starting WAIS backend on http://127.0.0.1:8000
start "WAIS Backend" py -3 server.py
echo Starting static frontend server on http://127.0.0.1:5500
start "WAIS Frontend" py -3 -m http.server 5500 --directory frontend
ping -n 3 127.0.0.1 >nul
start "" http://127.0.0.1:8000
exit /b 0
