@echo off
REM Gaming Performance Analysis System - Windows Installation Script
REM ================================================================

echo.
echo 🚀 Gaming Performance Analysis System - Installation
echo ================================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://python.org
    pause
    exit /b 1
)

echo ✅ Python found
python --version

REM Check Python version
python -c "import sys; exit(0 if sys.version_info >= (3, 8) else 1)" >nul 2>&1
if errorlevel 1 (
    echo ❌ Python 3.8+ required
    python -c "import sys; print(f'Current version: {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}')"
    pause
    exit /b 1
)

echo ✅ Python version compatible

REM Run deployment script
echo.
echo 🔧 Running deployment script...
python deploy.py

if errorlevel 1 (
    echo.
    echo ❌ Deployment failed. Check the errors above.
    pause
    exit /b 1
)

echo.
echo 🎉 Installation completed successfully!
echo.
echo 📚 Quick Start:
echo   1. Activate virtual environment: venv\Scripts\activate
echo   2. Run example: python examples\basic_usage.py
echo   3. Check documentation in README.md
echo.
pause
