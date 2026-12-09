# start_app.ps1 - Launches both Backend and Frontend servers in the current terminal.
# Press Ctrl+C once to stop both.

Write-Host "==========================================" -ForegroundColor Cyan
Write-Host "🚀 Starting Book API Full-Stack Services" -ForegroundColor Cyan
Write-Host "==========================================" -ForegroundColor Cyan

# 1. Start FastAPI Backend on port 8000 (runs in the background, output shares this terminal)
Write-Host "`n[1/2] Starting FastAPI Backend (http://127.0.0.1:8000)..." -ForegroundColor Yellow
$backend = Start-Process python `
    -ArgumentList "-m", "uvicorn", "book_cache.main:app", "--reload" `
    -WorkingDirectory $PSScriptRoot `
    -NoNewWindow -PassThru

Write-Host "Backend Docs: http://127.0.0.1:8000/docs" -ForegroundColor DarkGray
Write-Host "Frontend App: http://localhost:5173" -ForegroundColor DarkGray
Write-Host "Press Ctrl+C to stop both servers.`n" -ForegroundColor DarkGray

# 2. Start React Frontend on port 5173 (runs in the foreground)
Write-Host "[2/2] Starting React Frontend (http://localhost:5173)..." -ForegroundColor Green
Push-Location "$PSScriptRoot\frontend"
try {
    npm run dev
}
finally {
    Pop-Location
    # Stop the backend and any child processes (uvicorn --reload spawns a worker)
    if ($backend -and -not $backend.HasExited) {
        Write-Host "`nStopping backend..." -ForegroundColor Yellow
        taskkill /PID $backend.Id /T /F | Out-Null
    }
    Write-Host "✅ All servers stopped." -ForegroundColor Green
}
