@echo off
title Virtual Mouse Control System

echo ============================================
echo   Virtual Mouse Control System - Launcher
echo ============================================
echo.

:: ── Check if npm is available ──────────────────────────────────────────────
where npm >nul 2>&1
if errorlevel 1 (
    echo [ERROR] npm not found. Please install Node.js from https://nodejs.org
    pause
    exit /b 1
)

:: ── Check if py is available ───────────────────────────────────────────────
where py >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python launcher not found. Please install Python 3.10+.
    pause
    exit /b 1
)

:: ── Start Frontend in a new window ─────────────────────────────────────────
echo [1/2] Starting Frontend Dashboard...
start "Virtual Mouse - Frontend" cmd /k "cd /d %~dp0frontend && npm run dev"

:: ── Small delay to let the terminal open ───────────────────────────────────
timeout /t 2 /nobreak >nul

:: ── Start Backend (Controller + API server) in a new window ────────────────
echo [2/2] Starting Backend Controller...
start "Virtual Mouse - Backend" cmd /k "cd /d %~dp0Backend && py main.py"

echo.
echo ============================================
echo   Both services are starting up!
echo   Frontend: http://localhost:5173
echo   Backend:  http://localhost:8000
echo ============================================
echo.
echo   Close either window to stop that service.
echo   Press any key to close this launcher...
pause >nul
