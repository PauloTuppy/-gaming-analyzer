# 🚀 Gaming Performance Analysis System - Deployment Guide

## 📋 System Requirements

### **Minimum Requirements**
- **Python**: 3.8 or higher
- **RAM**: 512MB available memory
- **Storage**: 100MB free space
- **OS**: Windows 10+, macOS 10.14+, or Linux (Ubuntu 18.04+)

### **Recommended Requirements**
- **Python**: 3.9 or higher
- **RAM**: 2GB available memory
- **Storage**: 500MB free space
- **CPU**: Multi-core processor for batch processing

## 🔧 Installation Methods

### **Method 1: Automated Installation (Recommended)**

#### Windows:
```cmd
# Download and run the installation script
install.bat
```

#### macOS/Linux:
```bash
# Make script executable and run
chmod +x install.sh
./install.sh
```

### **Method 2: Manual Installation**

#### Step 1: Clone/Download the System
```bash
# If using git
git clone <repository-url>
cd gaming_analyzer

# Or download and extract the ZIP file
```

#### Step 2: Set Up Python Environment
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate
```

#### Step 3: Install Dependencies
```bash
# Upgrade pip
pip install --upgrade pip

# Install requirements
pip install -r requirements.txt

# Install package in development mode
pip install -e .
```

#### Step 4: Verify Installation
```bash
# Run quick deployment test
python quick_deploy.py

# Run full validation
python validate_system.py
```

## 🧪 Testing the Installation

### **Quick Test**
```python
from gaming_analyzer import PostGameAnalyzer, AnalysisConfig

# Initialize analyzer
config = AnalysisConfig()
analyzer = PostGameAnalyzer(config)

print("✅ System installed successfully!")
```

### **Full Test with Sample Data**
```bash
# Run the demo script
python demo.py

# Run comprehensive tests
python test_system.py
```

## 📊 Usage Examples

### **Basic Analysis**
```python
from gaming_analyzer import PostGameAnalyzer

# Initialize analyzer
analyzer = PostGameAnalyzer()

# Sample replay data structure
replay_data = {
    'metadata': {
        'match_id': 'match_001',
        'duration': 1800,  # seconds
        'game_mode': 'classic',
        'map': 'bermuda'
    },
    'shots': [
        {'hit': True, 'headshot': False, 'timestamp': 120},
        {'hit': False, 'headshot': False, 'timestamp': 125},
        # ... more shot data
    ],
    'positions': [
        {'x': 100, 'y': 200, 'timestamp': 0, 'safe': True},
        {'x': 150, 'y': 220, 'timestamp': 30, 'safe': False},
        # ... more position data
    ],
    'engagements': [
        {'won': True, 'timestamp': 200, 'good_decision': True},
        # ... more engagement data
    ],
    # Additional data categories...
    'utility_usage': [],
    'economy': {},
    'ammo_usage': [],
    'inputs': [],
    'movement': []
}

# Analyze gameplay
result = analyzer.analyze_gameplay(replay_data, player_id="player_123")

# Access results
print(f"Overall Score: {result.performance_report.overall_score:.1%}")
print(f"Skill Level: {result.skill_assessment.overall_skill_level.value}")
print(f"Top Weakness: {result.skill_assessment.weaknesses[0].value}")

# Get recommendations
for rec in result.improvement_recommendations[:3]:
    print(f"• {rec.title}: {rec.expected_improvement:.1%} improvement")
```

### **Batch Processing**
```python
# Process multiple matches
player_results = []

for match_data in match_list:
    result = analyzer.analyze_gameplay(match_data, player_id)
    player_results.append(result)

# Get progress overview
progress = analyzer.get_player_progress(player_id, sessions=10)
print(f"Overall Improvement: {progress['overall_improvement']:.1%}")
```

### **Custom Configuration**
```python
from gaming_analyzer import AnalysisConfig

# Create custom configuration
config = AnalysisConfig(
    max_recommendations=3,
    focus_on_weaknesses=True,
    confidence_threshold=0.8
)

# Use with analyzer
analyzer = PostGameAnalyzer(config)
```

## 🔧 Configuration Options

### **Analysis Settings**
```yaml
analysis:
  skill_categories:
    - aim_accuracy
    - positioning
    - decision_making
    - resource_management
    - mechanical_skill
  benchmark_levels:
    - beginner
    - intermediate
    - advanced
    - expert
  min_sessions_for_trends: 5
  confidence_threshold: 0.8
```

### **Recommendation Settings**
```yaml
recommendations:
  max_recommendations: 5
  focus_on_weaknesses: true
  include_time_estimates: true
  personalization_level: "high"
```

### **Visualization Settings**
```yaml
visualization:
  theme: "modern"
  color_scheme: "professional"
  export_format: "html"
```

## 📁 Project Structure

```
gaming_analyzer/
├── gaming_analyzer/           # Main package
│   ├── __init__.py           # Package interface
│   ├── core/                 # Core analysis components
│   │   ├── analyzer.py       # Main analyzer
│   │   ├── metrics.py        # Performance calculations
│   │   ├── skill_assessment.py  # Skill evaluation
│   │   └── recommendations.py   # Improvement suggestions
│   ├── config/               # Configuration management
│   │   └── settings.py       # Settings and benchmarks
│   ├── types/                # Type definitions
│   │   └── analysis_types.py # Data structures
│   ├── data/                 # Data processing (future)
│   ├── visualization/        # Dashboard components (future)
│   └── utils/                # Utility functions (future)
├── examples/                 # Usage examples
├── dist/                     # Deployment packages
├── requirements.txt          # Dependencies
├── setup.py                  # Package setup
├── README.md                 # Documentation
├── deploy.py                 # Deployment script
├── demo.py                   # Demonstration
└── validate_system.py        # System validation
```

## 🚨 Troubleshooting

### **Common Issues**

#### "Module not found" errors
```bash
# Ensure virtual environment is activated
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Reinstall package
pip install -e .
```

#### Python version issues
```bash
# Check Python version
python --version

# Must be 3.8 or higher
# Install newer Python if needed
```

#### Import errors
```bash
# Check if all files are present
python validate_system.py

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

### **Performance Issues**

#### Slow analysis
- Reduce data size for testing
- Use batch processing for multiple matches
- Consider upgrading hardware

#### Memory issues
- Process matches individually
- Clear results after processing
- Increase available RAM

## 🔒 Security Considerations

### **Data Privacy**
- All analysis is performed locally
- No data is sent to external servers
- Replay data remains on your system

### **Safe Usage**
- Only analyze your own gameplay data
- Respect game terms of service
- Use for educational purposes only

## 📞 Support

### **Documentation**
- Check README.md for detailed information
- Review examples/ directory for usage patterns
- See PROJECT_STATUS.md for system overview

### **Self-Diagnosis**
```bash
# Run system validation
python validate_system.py

# Check deployment status
python quick_deploy.py

# Test with sample data
python demo.py
```

### **Common Solutions**
1. **Restart your terminal** after installation
2. **Activate virtual environment** before running
3. **Check Python version** (must be 3.8+)
4. **Reinstall dependencies** if imports fail
5. **Run validation script** to identify issues

## 🎯 Next Steps After Installation

1. **Verify Installation**: Run `python quick_deploy.py`
2. **Try Examples**: Check the `examples/` directory
3. **Integrate Data**: Connect your replay data source
4. **Customize Config**: Modify settings for your needs
5. **Build Dashboard**: Implement visualization components

## 🎉 Success Indicators

✅ **Installation Successful When:**
- All imports work without errors
- Sample analysis completes successfully
- Validation script passes all tests
- Demo script runs and shows results
- Configuration loads properly

The system is now ready for production use! 🚀
