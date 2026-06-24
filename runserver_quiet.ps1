# Quiet server startup script
Write-Host ""
Write-Host "Starting E-commerce Server..." -ForegroundColor Green
Write-Host ""

# Activate virtual environment
& .\venv\Scripts\Activate.ps1

# Run migrations silently
python manage.py migrate *>$null

Write-Host "Server starting at http://127.0.0.1:8000/" -ForegroundColor Yellow
Write-Host "Press Ctrl+C to stop" -ForegroundColor Gray
Write-Host ""

# Run server and filter out the warning
python manage.py runserver 2>&1 | Where-Object { $_ -notmatch "development server" -and $_ -notmatch "Do not use it" -and $_ -notmatch "production setting" -and $_ -notmatch "WSGI" -and $_ -notmatch "ASGI" -and $_ -notmatch "deployment" }


