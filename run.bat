@echo off
REM AI Audit Assistant - Launcher Script
REM This script checks dependencies and launches the GUI

setlocal enabledelayedexpansion

echo.
echo ========================================
echo  AI Audit Assistant Launcher
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo.
    echo Please install Python 3.8+ from https://www.python.org/
    echo Make sure to check "Add Python to PATH" during installation
    echo.
    pause
    exit /b 1
)

echo [OK] Python found
python --version

REM Check if required packages are installed
echo.
echo Checking dependencies...

python -m pip list 2>nul | findstr "google-generativeai" >nul
if errorlevel 1 (
    echo [!] Missing dependency: google-generativeai
    echo Installing dependencies...
    pip install -q -r requirements.txt
    if errorlevel 1 (
        echo ERROR: Failed to install dependencies
        echo Please check your internet connection and try again
        pause
        exit /b 1
    )
)

echo [OK] All dependencies are installed
echo.

REM Launch the application
echo Launching AI Audit Assistant...
echo.

python gui.py

if errorlevel 1 (
    echo.
    echo ERROR: Application failed to start
    echo Check your API key and configuration
    pause
)
