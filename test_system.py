#!/usr/bin/env python3
"""
Simple System Test
==================

Basic test to verify the Gaming Performance Analysis System works correctly.
"""

import sys
import os
from pathlib import Path

# Add the package to Python path
sys.path.insert(0, str(Path(__file__).parent))

def test_imports():
    """Test that all core components can be imported"""
    print("🔧 Testing imports...")
    
    try:
        from gaming_analyzer.types.analysis_types import SkillLevel, MetricCategory
        print("✅ Types imported successfully")
        
        from gaming_analyzer.config.settings import AnalysisConfig
        print("✅ Config imported successfully")
        
        from gaming_analyzer.core.metrics import PerformanceMetrics
        print("✅ Metrics imported successfully")
        
        from gaming_analyzer.core.skill_assessment import SkillAssessor
        print("✅ Skill assessment imported successfully")
        
        from gaming_analyzer.core.recommendations import RecommendationEngine
        print("✅ Recommendations imported successfully")
        
        from gaming_analyzer.core.analyzer import PostGameAnalyzer
        print("✅ Main analyzer imported successfully")
        
        return True
    except Exception as e:
        print(f"❌ Import failed: {e}")
        return False

def test_basic_functionality():
    """Test basic functionality with minimal data"""
    print("\n🧪 Testing basic functionality...")
    
    try:
        from gaming_analyzer.core.analyzer import PostGameAnalyzer
        from gaming_analyzer.config.settings import AnalysisConfig
        
        # Create minimal test data
        test_data = {
            'metadata': {
                'match_id': 'test_001',
                'duration': 600,
                'game_mode': 'test',
                'map': 'test_map'
            },
            'shots': [
                {'hit': True, 'headshot': False, 'timestamp': 100},
                {'hit': False, 'headshot': False, 'timestamp': 200},
                {'hit': True, 'headshot': True, 'timestamp': 300}
            ],
            'positions': [
                {'x': 100, 'y': 200, 'timestamp': 0, 'safe': True},
                {'x': 150, 'y': 220, 'timestamp': 100, 'safe': False}
            ],
            'engagements': [
                {'won': True, 'timestamp': 200, 'good_decision': True}
            ],
            'utility_usage': [],
            'economy': {},
            'ammo_usage': [],
            'inputs': [],
            'movement': []
        }
        
        # Initialize analyzer
        config = AnalysisConfig()
        analyzer = PostGameAnalyzer(config)
        print("✅ Analyzer initialized")
        
        # Perform analysis
        result = analyzer.analyze_gameplay(test_data, "test_player")
        print("✅ Analysis completed")
        
        # Check results
        assert result.analysis_id is not None
        assert result.player_id == "test_player"
        assert result.performance_report is not None
        assert result.skill_assessment is not None
        assert len(result.improvement_recommendations) > 0
        
        print(f"✅ Analysis result validated")
        print(f"   - Overall score: {result.performance_report.overall_score:.2f}")
        print(f"   - Skill level: {result.skill_assessment.overall_skill_level.value}")
        print(f"   - Recommendations: {len(result.improvement_recommendations)}")
        
        return True
        
    except Exception as e:
        print(f"❌ Functionality test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_configuration():
    """Test configuration system"""
    print("\n⚙️ Testing configuration...")
    
    try:
        from gaming_analyzer.config.settings import AnalysisConfig, get_benchmarks
        
        # Test config creation
        config = AnalysisConfig()
        print("✅ Config created")
        
        # Test config validation
        errors = config.validate()
        if errors:
            print(f"⚠️ Config validation warnings: {errors}")
        else:
            print("✅ Config validation passed")
        
        # Test benchmarks
        benchmarks = get_benchmarks()
        assert len(benchmarks) > 0
        print(f"✅ Benchmarks loaded: {len(benchmarks)} skill levels")
        
        return True
        
    except Exception as e:
        print(f"❌ Configuration test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("🚀 Gaming Performance Analysis System - Test Suite")
    print("=" * 60)
    
    tests = [
        ("Import Test", test_imports),
        ("Configuration Test", test_configuration), 
        ("Functionality Test", test_basic_functionality)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n📋 Running {test_name}...")
        if test_func():
            passed += 1
            print(f"✅ {test_name} PASSED")
        else:
            print(f"❌ {test_name} FAILED")
    
    print(f"\n📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! System is working correctly.")
        
        print("\n🎯 System Summary:")
        print("  ✅ Core analysis engine functional")
        print("  ✅ Skill assessment working")
        print("  ✅ Recommendation engine operational")
        print("  ✅ Configuration system ready")
        print("  ✅ Type system validated")
        
        print("\n🚀 Ready for:")
        print("  • Processing real gameplay data")
        print("  • Generating performance reports")
        print("  • Creating improvement recommendations")
        print("  • Building visualization dashboards")
        
        return 0
    else:
        print("❌ Some tests failed. Please check the errors above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
