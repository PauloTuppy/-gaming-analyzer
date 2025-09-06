@echo off
REM Gaming Performance Analysis System - GitHub Deployment Script
REM ==============================================================

echo.
echo 🚀 Gaming Performance Analysis System - GitHub Deployment
echo ==============================================================
echo.

REM Check if git is installed
git --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Git is not installed or not in PATH
    echo Please install Git from https://git-scm.com/
    pause
    exit /b 1
)

echo ✅ Git found
git --version

echo.
echo 📁 Current directory contents:
dir /b

echo.
echo 🔧 Initializing Git repository...
git init

echo.
echo 📝 Adding all files to Git...
git add .

echo.
echo 💾 Creating initial commit...
git commit -m "Gaming Performance Analysis System v1.0 - Initial Release"

echo.
echo ⚠️  IMPORTANT: Before pushing to GitHub, you need to:
echo    1. Create a new repository on GitHub.com
echo    2. Copy the repository URL
echo    3. Replace 'yourusername' in the next command with your GitHub username
echo    4. Replace 'gaming-analyzer' with your repository name if different
echo.

echo 📋 Example commands to run next:
echo    git remote add origin https://github.com/YOURUSERNAME/gaming-analyzer
echo    git branch -M main
echo    git push -u origin main
echo.

echo 🎯 Repository is ready for GitHub deployment!
echo    Run the commands above with your actual GitHub repository URL.
echo.

pause
