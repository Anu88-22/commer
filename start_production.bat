@echo off
title E-commerce Production Server
color 0B
echo ========================================
echo   PRODUCTION SERVER (Waitress)
echo ========================================
echo.
echo Installing Waitress (if not installed)...
call venv\Scripts\activate.bat
pip install waitress >nul 2>&1

echo.
echo Starting production server...
echo Server will be available at http://127.0.0.1:8000/
echo Press Ctrl+C to stop
echo ========================================
echo.

waitress-serve --port=8000 ecommerce_project.wsgi:application

pause


