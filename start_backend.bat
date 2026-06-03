@echo off
REM Start the WAIS Python backend on port 8000.
cd /d "%~dp0"
echo Starting WAIS backend on http://127.0.0.1:8000
start "WAIS Backend" py -3 server.py
exit /b 0
