@echo off
title CineBook - Movie Ticket Booking System (College DS Mini Project)
color 0B
cls
echo ======================================================================
echo    CINEBOOK: MOVIE TICKET BOOKING SYSTEM - MINI PROJECT
echo    Theme: Modern Cinema (Navy, Purple, Red Accents)
echo    Includes: 4 Screens + 5-Minute Seat Lock + SQLite DB + DS Engine
echo ======================================================================
echo.

REM Check if Python is available
python --version >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    echo [OK] Python detected. Starting CineBook Python + SQLite Server...
    echo.
    echo Open your browser at: http://localhost:8000
    echo Press Ctrl+C in this terminal window anytime to stop.
    echo.
    start http://localhost:8000
    python backend\server.py
    pause
    exit /b
)

REM Check if Node is available
node --version >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    echo [OK] Node.js detected. Starting CineBook Node + SQLite Server...
    echo.
    echo Open your browser at: http://localhost:8000
    echo Press Ctrl+C in this terminal window anytime to stop.
    echo.
    start http://localhost:8000
    node backend\server.js
    pause
    exit /b
)

REM Fallback if neither runtime is on PATH
echo [NOTICE] Neither Python nor Node was found on PATH.
echo Opening standalone web interface in your default browser...
start frontend\index.html
pause
