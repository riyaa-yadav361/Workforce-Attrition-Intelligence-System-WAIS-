@echo off
REM Start a simple frontend server for the WAIS static files on port 5500.
cd /d "%~dp0"
echo Starting static frontend server on http://127.0.0.1:5500
start "WAIS Frontend" py -3 -m http.server 5500 --directory frontend
exit /b 0
