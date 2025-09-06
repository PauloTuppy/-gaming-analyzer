#!/usr/bin/env python3
"""
Quick Deployment Test
====================

Simple deployment test to verify the system works.
"""

import sys
import os
from pathlib import Path

def main():
    print("🚀 Gaming Performance Analysis System - Quick Deployment Test")
    print("=" * 70)
    
    # Check Python version
    print(f"🐍 Python Version: {sys.version}")
    if sys.version_info < (3, 8):
        print("❌ Python 3.8+ required")
        return 1
    print("✅ Python version compatible")
    
    # Check project structure
    print("\n📁 Checking project structure...")
    project_root = Path(__file__).parent
    
    required_files = [
        "gaming_analyzer/__init__.py",
        "gaming_analyzer/core/analyzer.py",
        "gaming_analyzer/core/metrics.py",
        "gaming_analyzer/core/skill_assessment.py",
        "gaming_analyzer/core/recommendations.py",
        "gaming_analyzer/config/settings.py",
        "gaming_analyzer/types/analysis_types.py",
        "requirements.txt"
    ]
    
    missing_files = []
    for file_path in required_files:
        full_path = project_root / file_path
        if full_path.exists():
            print(f"  ✅ {file_path}")
        else:
            print(f"  ❌ {file_path}")
            missing_files.append(file_path)
    
    if missing_files:
        print(f"\n❌ Missing files: {missing_files}")
        return 1
    
    # Test imports
    print("\n🔧 Testing imports...")
    sys.path.insert(0, str(project_root))
    
    try:
        from gaming_analyzer.types.analysis_types import SkillLevel, MetricCategory
        print("  ✅ Types imported")
        
        from gaming_analyzer.config.settings import AnalysisConfig
        print("  ✅ Config imported")
        
        from gaming_analyzer.core.analyzer import PostGameAnalyzer
        print("  ✅ Analyzer imported")
        
    except Exception as e:
        print(f"  ❌ Import failed: {e}")
        return 1
    
    # Test basic functionality
    print("\n🧪 Testing basic functionality...")
    
    try:
        # Create test data
        test_data = {
            'metadata': {'match_id': 'test', 'duration': 600, 'game_mode': 'test', 'map': 'test'},
            'shots': [{'hit': True, 'headshot': False, 'timestamp': 100}],
            'positions': [{'x': 100, 'y': 200, 'timestamp': 0, 'safe': True}],
            'engagements': [{'won': True, 'timestamp': 200}],
            'utility_usage': [], 'economy': {}, 'ammo_usage': [], 'inputs': [], 'movement': []
        }
        
        # Initialize and run analysis
        config = AnalysisConfig()
        analyzer = PostGameAnalyzer(config)
        result = analyzer.analyze_gameplay(test_data, "test_player")
        
        print("  ✅ Analysis completed successfully")
        print(f"  📊 Overall Score: {result.performance_report.overall_score:.1%}")
        print(f"  🎯 Skill Level: {result.skill_assessment.overall_skill_level.value}")
        print(f"  💡 Recommendations: {len(result.improvement_recommendations)}")
        
    except Exception as e:
        print(f"  ❌ Functionality test failed: {e}")
        import traceback
        traceback.print_exc()
        return 1
    
    # Success!
    print("\n🎉 DEPLOYMENT TEST SUCCESSFUL!")
    print("\n✅ System Status:")
    print("  • Core analysis engine: Working")
    print("  • Skill assessment: Working") 
    print("  • Recommendations: Working")
    print("  • Configuration: Working")
    print("  • All imports: Working")
    
    print("\n🎯 System Ready For:")
    print("  • Processing real gameplay data")
    print("  • Generating performance reports")
    print("  • Creating improvement recommendations")
    print("  • Tracking player progress")
    
    print("\n📚 Next Steps:")
    print("  1. Install dependencies: pip install -r requirements.txt")
    print("  2. Run full demo: python demo.py")
    print("  3. Integrate with your data source")
    print("  4. Customize configuration as needed")
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
