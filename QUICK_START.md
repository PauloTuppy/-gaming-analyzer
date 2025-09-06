# 🚀 Quick Start Guide - Gaming Performance Analysis System

## ⚡ 5-Minute Setup

### 1. **Download & Install**
```bash
# Windows: Double-click install.bat
# macOS/Linux: Run ./install.sh
```

### 2. **Verify Installation**
```bash
python quick_deploy.py
```

### 3. **Run Example**
```bash
python examples/basic_usage.py
```

**That's it! Your system is ready.** ✅

---

## 🎯 Basic Usage

### **Analyze a Match**
```python
from gaming_analyzer import PostGameAnalyzer

# Initialize
analyzer = PostGameAnalyzer()

# Your replay data
replay_data = {
    'metadata': {'match_id': 'match_001', 'duration': 1800, 'map': 'bermuda'},
    'shots': [{'hit': True, 'headshot': False, 'timestamp': 120}],
    'positions': [{'x': 100, 'y': 200, 'timestamp': 0, 'safe': True}],
    'engagements': [{'won': True, 'timestamp': 200}],
    # ... more data
}

# Analyze
result = analyzer.analyze_gameplay(replay_data, "player_123")

# Results
print(f"Skill Level: {result.skill_assessment.overall_skill_level.value}")
print(f"Overall Score: {result.performance_report.overall_score:.1%}")
```

### **Get Recommendations**
```python
# Top 3 recommendations
for rec in result.improvement_recommendations[:3]:
    print(f"• {rec.title}: {rec.expected_improvement:.1%} improvement")
    print(f"  Time needed: {rec.time_investment_minutes} minutes")
    print(f"  Action: {rec.specific_actions[0]}")
```

---

## 📊 Data Format

### **Required Data Structure**
```python
replay_data = {
    'metadata': {
        'match_id': 'unique_id',
        'duration': 1800,  # seconds
        'game_mode': 'classic',
        'map': 'map_name'
    },
    'shots': [
        {
            'hit': True,           # Required
            'headshot': False,     # Required
            'timestamp': 120,      # Required
            'first_shot': True,    # Optional
            'tracking': False,     # Optional
            'flick': False,        # Optional
            'under_pressure': False # Optional
        }
    ],
    'positions': [
        {
            'x': 100,              # Required
            'y': 200,              # Required
            'timestamp': 0,        # Required
            'safe': True,          # Optional
            'angle_advantage': False, # Optional
            'purposeful_move': True   # Optional
        }
    ],
    'engagements': [
        {
            'won': True,           # Required
            'timestamp': 200,      # Required
            'good_decision': True, # Optional
            'risk_level': 'medium' # Optional
        }
    ],
    # Optional categories
    'utility_usage': [],
    'economy': {},
    'ammo_usage': [],
    'inputs': [],
    'movement': []
}
```

---

## 🎯 Common Use Cases

### **1. Single Match Analysis**
```python
result = analyzer.analyze_gameplay(replay_data, "player_123")
print(f"Weaknesses: {[w.value for w in result.skill_assessment.weaknesses]}")
```

### **2. Progress Tracking**
```python
# Analyze multiple matches
for match in matches:
    analyzer.analyze_gameplay(match, "player_123")

# Get progress
progress = analyzer.get_player_progress("player_123", sessions=10)
print(f"Improvement: {progress['overall_improvement']:.1%}")
```

### **3. Custom Configuration**
```python
from gaming_analyzer import AnalysisConfig

config = AnalysisConfig(
    max_recommendations=3,
    focus_on_weaknesses=True
)
analyzer = PostGameAnalyzer(config)
```

---

## 🔧 Troubleshooting

### **Import Errors**
```bash
# Activate virtual environment first
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Then run your script
python your_script.py
```

### **"Module not found"**
```bash
pip install -e .
```

### **Python version issues**
```bash
python --version  # Must be 3.8+
```

---

## 📈 What You Get

### **Performance Metrics**
- **Aim**: Accuracy, headshot rate, consistency
- **Positioning**: Map coverage, safety, rotations
- **Decision Making**: Engagement quality, risk management
- **Resources**: Economy efficiency, utility usage
- **Mechanical**: Reaction time, movement, precision

### **Skill Assessment**
- **Current Level**: Beginner → Intermediate → Advanced → Expert
- **Strengths**: Your best skill categories
- **Weaknesses**: Areas needing improvement
- **Progress**: Improvement trends over time

### **Personalized Recommendations**
- **Specific Actions**: Exact steps to improve
- **Time Estimates**: How long to practice
- **Expected Results**: Predicted improvement
- **Priority Ranking**: Most important first

---

## 🎓 Next Steps

1. **Try the Example**: `python examples/basic_usage.py`
2. **Read Full Docs**: Check `DEPLOYMENT_GUIDE.md`
3. **Integrate Your Data**: Replace sample data with real replays
4. **Customize Settings**: Modify configuration as needed
5. **Build Dashboard**: Add visualization components

---

## ✅ Success Checklist

- [ ] Installation completed without errors
- [ ] `python quick_deploy.py` shows "DEPLOYMENT TEST SUCCESSFUL"
- [ ] Example script runs and shows analysis results
- [ ] You understand the data format requirements
- [ ] You can import and use the analyzer

**Ready to analyze your gameplay!** 🎯

---

*For detailed documentation, see `DEPLOYMENT_GUIDE.md` and `README.md`*
