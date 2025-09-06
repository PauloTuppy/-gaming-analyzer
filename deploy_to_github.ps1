# Gaming Performance Analysis System - GitHub Deployment Script (PowerShell)
# ===============================================================================

Write-Host ""
Write-Host "🚀 Gaming Performance Analysis System - GitHub Deployment" -ForegroundColor Green
Write-Host "==============================================================================="
Write-Host ""

# Check if git is installed
try {
    $gitVersion = git --version
    Write-Host "✅ Git found: $gitVersion" -ForegroundColor Green
} catch {
    Write-Host "❌ Git is not installed or not in PATH" -ForegroundColor Red
    Write-Host "Please install Git from https://git-scm.com/" -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host ""
Write-Host "📁 Current directory contents:" -ForegroundColor Cyan
Get-ChildItem -Name

Write-Host ""
Write-Host "🔧 Initializing Git repository..." -ForegroundColor Yellow
git init

Write-Host ""
Write-Host "📝 Adding all files to Git..." -ForegroundColor Yellow
git add .

Write-Host ""
Write-Host "💾 Creating initial commit..." -ForegroundColor Yellow
git commit -m "Gaming Performance Analysis System v1.0 - Initial Release"

Write-Host ""
Write-Host "⚠️  IMPORTANT: Before pushing to GitHub, you need to:" -ForegroundColor Yellow
Write-Host "   1. Create a new repository on GitHub.com" -ForegroundColor White
Write-Host "   2. Copy the repository URL" -ForegroundColor White
Write-Host "   3. Replace 'YOURUSERNAME' with your GitHub username" -ForegroundColor White
Write-Host "   4. Replace 'gaming-analyzer' with your repository name if different" -ForegroundColor White
Write-Host ""

Write-Host "📋 Commands to run next:" -ForegroundColor Cyan
Write-Host "   git remote add origin https://github.com/YOURUSERNAME/gaming-analyzer" -ForegroundColor White
Write-Host "   git branch -M main" -ForegroundColor White
Write-Host "   git push -u origin main" -ForegroundColor White
Write-Host ""

Write-Host "🎯 Repository is ready for GitHub deployment!" -ForegroundColor Green
Write-Host "   Run the commands above with your actual GitHub repository URL." -ForegroundColor White
Write-Host ""

Read-Host "Press Enter to continue"
