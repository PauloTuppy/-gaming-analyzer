"""
System Validation Script
========================

Manual validation of the Gaming Performance Analysis System components.
"""

def validate_file_structure():
    """Validate that all required files exist"""
    import os
    from pathlib import Path
    
    print("📁 Validating file structure...")
    
    required_files = [
        "gaming_analyzer/__init__.py",
        "gaming_analyzer/types/__init__.py",
        "gaming_analyzer/types/analysis_types.py",
        "gaming_analyzer/config/__init__.py", 
        "gaming_analyzer/config/settings.py",
        "gaming_analyzer/core/__init__.py",
        "gaming_analyzer/core/analyzer.py",
        "gaming_analyzer/core/metrics.py",
        "gaming_analyzer/core/skill_assessment.py",
        "gaming_analyzer/core/recommendations.py",
        "requirements.txt",
        "setup.py",
        "README.md"
    ]
    
    missing_files = []
    for file_path in required_files:
        if not Path(file_path).exists():
            missing_files.append(file_path)
        else:
            print(f"  ✅ {file_path}")
    
    if missing_files:
        print(f"  ❌ Missing files: {missing_files}")
        return False
    
    print("✅ All required files present")
    return True

def validate_imports():
    """Validate that imports work correctly"""
    print("\n🔧 Validating imports...")
    
    try:
        # Test basic type imports
        import sys
        sys.path.insert(0, '.')
        
        from gaming_analyzer.types.analysis_types import SkillLevel, MetricCategory
        print("  ✅ Types imported")
        
        from gaming_analyzer.config.settings import AnalysisConfig
        print("  ✅ Config imported")
        
        from gaming_analyzer.core.metrics import PerformanceMetrics
        print("  ✅ Metrics imported")
        
        from gaming_analyzer.core.skill_assessment import SkillAssessor
        print("  ✅ Skill assessment imported")
        
        from gaming_analyzer.core.recommendations import RecommendationEngine
        print("  ✅ Recommendations imported")
        
        from gaming_analyzer.core.analyzer import PostGameAnalyzer
        print("  ✅ Main analyzer imported")
        
        print("✅ All imports successful")
        return True
        
    except Exception as e:
        print(f"  ❌ Import error: {e}")
        return False

def validate_basic_functionality():
    """Test basic system functionality"""
    print("\n🧪 Validating basic functionality...")
    
    try:
        import sys
        sys.path.insert(0, '.')
        
        from gaming_analyzer.core.analyzer import PostGameAnalyzer
        from gaming_analyzer.config.settings import AnalysisConfig
        
        # Create test data
        test_data = {
            'metadata': {'match_id': 'test', 'duration': 600, 'game_mode': 'test', 'map': 'test'},
            'shots': [{'hit': True, 'headshot': False, 'timestamp': 100}],
            'positions': [{'x': 100, 'y': 200, 'timestamp': 0, 'safe': True}],
            'engagements': [{'won': True, 'timestamp': 200}],
            'utility_usage': [], 'economy': {}, 'ammo_usage': [], 'inputs': [], 'movement': []
        }
        
        # Test analyzer creation
        config = AnalysisConfig()
        analyzer = PostGameAnalyzer(config)
        print("  ✅ Analyzer created")
        
        # Test analysis
        result = analyzer.analyze_gameplay(test_data, "test_player")
        print("  ✅ Analysis completed")
        
        # Validate result
        assert result.analysis_id is not None
        assert result.player_id == "test_player"
        assert result.performance_report is not None
        assert result.skill_assessment is not None
        print("  ✅ Result validated")
        
        print("✅ Basic functionality working")
        return True
        
    except Exception as e:
        print(f"  ❌ Functionality error: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Run validation"""
    print("🚀 Gaming Performance Analysis System - Validation")
    print("=" * 60)
    
    tests = [
        ("File Structure", validate_file_structure),
        ("Import System", validate_imports),
        ("Basic Functionality", validate_basic_functionality)
    ]
    
    passed = 0
    for test_name, test_func in tests:
        if test_func():
            passed += 1
    
    print(f"\n📊 Validation Results: {passed}/{len(tests)} tests passed")
    
    if passed == len(tests):
        print("\n🎉 System validation successful!")
        print("\n✅ The Gaming Performance Analysis System is ready for use:")
        print("  • Core analysis engine implemented")
        print("  • Skill assessment system working")
        print("  • Recommendation engine operational")
        print("  • Configuration system ready")
        print("  • All imports functioning correctly")
        
        print("\n🎯 Next Steps:")
        print("  1. Install dependencies: pip install -r requirements.txt")
        print("  2. Run full demo: python demo.py")
        print("  3. Implement visualization dashboard")
        print("  4. Add data processing pipeline")
        print("  5. Create web interface")
        
    else:
        print("\n❌ Validation failed. Please check the errors above.")

if __name__ == "__main__":
    main()
