#!/bin/bash
# Gaming Performance Analysis System - Unix/Linux/Mac Installation Script
# ========================================================================

echo ""
echo "🚀 Gaming Performance Analysis System - Installation"
echo "================================================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed"
    echo "Please install Python 3.8+ from your package manager or https://python.org"
    exit 1
fi

echo "✅ Python found"
python3 --version

# Check Python version
python3 -c "import sys; exit(0 if sys.version_info >= (3, 8) else 1)" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "❌ Python 3.8+ required"
    python3 -c "import sys; print(f'Current version: {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}')"
    exit 1
fi

echo "✅ Python version compatible"

# Make deployment script executable
chmod +x deploy.py

# Run deployment script
echo ""
echo "🔧 Running deployment script..."
python3 deploy.py

if [ $? -ne 0 ]; then
    echo ""
    echo "❌ Deployment failed. Check the errors above."
    exit 1
fi

echo ""
echo "🎉 Installation completed successfully!"
echo ""
echo "📚 Quick Start:"
echo "  1. Activate virtual environment: source venv/bin/activate"
echo "  2. Run example: python examples/basic_usage.py"
echo "  3. Check documentation in README.md"
echo ""
