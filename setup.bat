@echo off
REM AI Audit Assistant - Setup Script
REM This script sets up the application and configures dependencies

setlocal enabledelayedexpansion

echo.
echo ========================================
echo  AI Audit Assistant Setup
echo ========================================
echo.

REM Check Python installation
echo Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo.
    echo ERROR: Python is not installed
    echo.
    echo This application requires Python 3.8 or newer
    echo Please install Python from: https://www.python.org/downloads/
    echo.
    echo During installation, make sure to:
    echo   1. Check "Add Python to PATH"
    echo   2. Choose "Install for all users" (recommended)
    echo.
    pause
    exit /b 1
)

for /f "tokens=*" %%i in ('python --version') do set PYTHON_VERSION=%%i
echo [OK] %PYTHON_VERSION%
echo.

REM Upgrade pip
echo Upgrading pip...
python -m pip install --upgrade pip -q
if errorlevel 1 (
    echo WARNING: Failed to upgrade pip
)
echo.

REM Install dependencies
echo Installing required packages...
pip install -r requirements.txt
if errorlevel 1 (
    echo.
    echo ERROR: Failed to install dependencies
    echo Please check your internet connection and try again
    pause
    exit /b 1
)
echo [OK] Dependencies installed successfully
echo.

REM Configure API key prompt
echo.
echo ========================================
echo  API Configuration
echo ========================================
echo.
echo To use this application, you need a Gemini API key
echo.
echo 1. Visit: https://aistudio.google.com/app/apikey
echo 2. Sign in with your Google account
echo 3. Click "Create API Key"
echo.
echo You can either:
echo   A) Set it as an environment variable (recommended)
echo   B) Enter it directly in the application
echo.

set /p SET_API="Do you want to set the API key now? (y/n) "
if /i "%SET_API%"=="y" (
    set /p API_KEY="Enter your Gemini API key: "
    setx GEMINI_API_KEY "!API_KEY!"
    echo.
    echo [OK] API key saved to system environment
    echo You may need to restart the application for changes to take effect
    echo.
)

echo ========================================
echo  Setup Complete!
echo ========================================
echo.
echo To launch the application, run:
echo   run.bat
echo.
echo Or double-click it from File Explorer
echo.
pause
