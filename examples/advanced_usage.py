#!/usr/bin/env python3
"""
Advanced Usage Example - Gaming Performance Analysis System
===========================================================

This example demonstrates advanced features including:
- Custom configuration
- Batch processing
- Progress tracking
- Training plan management
"""

import sys
from pathlib import Path
from datetime import datetime, timedelta

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from gaming_analyzer import PostGameAnalyzer, AnalysisConfig
from gaming_analyzer.types.analysis_types import SkillLevel, MetricCategory

def create_player_session_data():
    """Create multiple sessions for progress tracking"""
    base_data = {
        'metadata': {'match_id': 'session_{}', 'duration': 1800, 'game_mode': 'classic', 'map': 'bermuda'},
        'utility_usage': [], 'economy': {}, 'ammo_usage': [], 'inputs': [], 'movement': []
    }
    
    sessions = []
    
    # Session 1: Poor performance
    session1 = base_data.copy()
    session1['metadata']['match_id'] = 'session_001'
    session1.update({
        'shots': [
            {'hit': False, 'headshot': False, 'timestamp': 120},
            {'hit': True, 'headshot': False, 'timestamp': 180},
            {'hit': False, 'headshot': False, 'timestamp': 240},
        ],
        'positions': [
            {'x': 100, 'y': 200, 'timestamp': 0, 'safe': False},
            {'x': 120, 'y': 210, 'timestamp': 30, 'safe': False},
        ],
        'engagements': [
            {'won': False, 'timestamp': 200, 'good_decision': False},
        ]
    })
    sessions.append(session1)
    
    # Session 2: Improved performance
    session2 = base_data.copy()
    session2['metadata']['match_id'] = 'session_002'
    session2.update({
        'shots': [
            {'hit': True, 'headshot': False, 'timestamp': 120},
            {'hit': True, 'headshot': True, 'timestamp': 180},
            {'hit': False, 'headshot': False, 'timestamp': 240},
        ],
        'positions': [
            {'x': 100, 'y': 200, 'timestamp': 0, 'safe': True},
            {'x': 150, 'y': 220, 'timestamp': 30, 'safe': True},
        ],
        'engagements': [
            {'won': True, 'timestamp': 200, 'good_decision': True},
        ]
    })
    sessions.append(session2)
    
    # Session 3: Best performance
    session3 = base_data.copy()
    session3['metadata']['match_id'] = 'session_003'
    session3.update({
        'shots': [
            {'hit': True, 'headshot': True, 'timestamp': 120},
            {'hit': True, 'headshot': False, 'timestamp': 180},
            {'hit': True, 'headshot': True, 'timestamp': 240},
        ],
        'positions': [
            {'x': 100, 'y': 200, 'timestamp': 0, 'safe': True},
            {'x': 200, 'y': 250, 'timestamp': 30, 'safe': True},
        ],
        'engagements': [
            {'won': True, 'timestamp': 200, 'good_decision': True},
            {'won': True, 'timestamp': 400, 'good_decision': True},
        ]
    })
    sessions.append(session3)
    
    return sessions

def demonstrate_custom_configuration():
    """Demonstrate custom configuration options"""
    print("🔧 CUSTOM CONFIGURATION DEMO")
    print("=" * 50)
    
    # Create custom configuration
    custom_config = AnalysisConfig(
        max_recommendations=3,           # Limit recommendations
        focus_on_weaknesses=True,       # Focus on improvement areas
        confidence_threshold=0.9,       # Higher confidence requirement
        min_sessions_for_trends=2       # Lower threshold for trend analysis
    )
    
    print("✅ Custom configuration created:")
    print(f"  • Max recommendations: {custom_config.max_recommendations}")
    print(f"  • Focus on weaknesses: {custom_config.focus_on_weaknesses}")
    print(f"  • Confidence threshold: {custom_config.confidence_threshold}")
    print(f"  • Min sessions for trends: {custom_config.min_sessions_for_trends}")
    
    return custom_config

def demonstrate_batch_processing(analyzer, sessions):
    """Demonstrate batch processing of multiple sessions"""
    print("\n📊 BATCH PROCESSING DEMO")
    print("=" * 50)
    
    player_id = "advanced_player"
    results = []
    
    print(f"Processing {len(sessions)} sessions for player: {player_id}")
    
    for i, session in enumerate(sessions, 1):
        print(f"\n🔍 Processing session {i}...")
        result = analyzer.analyze_gameplay(session, player_id)
        results.append(result)
        
        print(f"  Overall Score: {result.performance_report.overall_score:.1%}")
        print(f"  Skill Level: {result.skill_assessment.overall_skill_level.value}")
        print(f"  Recommendations: {len(result.improvement_recommendations)}")
    
    print(f"\n✅ Batch processing completed: {len(results)} sessions analyzed")
    return results

def demonstrate_progress_tracking(analyzer, player_id):
    """Demonstrate progress tracking over multiple sessions"""
    print("\n📈 PROGRESS TRACKING DEMO")
    print("=" * 50)
    
    # Get progress information
    progress = analyzer.get_player_progress(player_id, sessions=10)
    
    if 'trends' in progress:
        print(f"📊 Progress Analysis for {player_id}:")
        print(f"  Sessions analyzed: {progress['sessions_analyzed']}")
        print(f"  Overall improvement: {progress['overall_improvement']:.1%}")
        print(f"  Current skill level: {progress['current_skill_level']}")
        
        print(f"\n📈 Skill Category Trends:")
        for category, trend_info in progress['trends'].items():
            direction_emoji = {
                'improving': '📈',
                'stable': '➡️',
                'declining': '📉'
            }.get(trend_info['direction'], '❓')
            
            print(f"  {direction_emoji} {category.replace('_', ' ').title()}: {trend_info['direction']}")
            print(f"    Improvement rate: {trend_info['improvement_rate']:.1%} per session")
            print(f"    Confidence: {trend_info['confidence']:.1%}")
        
        if 'training_plan_progress' in progress:
            plan_progress = progress['training_plan_progress']
            if plan_progress['status'] != 'no_plan':
                print(f"\n🎓 Training Plan Progress:")
                print(f"  Completion: {plan_progress['completion_percentage']:.1%}")
                print(f"  Weeks elapsed: {plan_progress['weeks_elapsed']}")
                print(f"  Estimated remaining: {plan_progress['estimated_weeks_remaining']} weeks")
    else:
        print(f"ℹ️ {progress['message']}")

def demonstrate_training_plan_management(results):
    """Demonstrate training plan management"""
    print("\n🎓 TRAINING PLAN MANAGEMENT DEMO")
    print("=" * 50)
    
    if not results:
        print("No results available for training plan demo")
        return
    
    latest_result = results[-1]
    training_plan = latest_result.training_plan
    
    if training_plan:
        print(f"📋 Training Plan for {training_plan.player_id}:")
        print(f"  Current Level: {latest_result.skill_assessment.overall_skill_level.value}")
        print(f"  Target Level: {training_plan.target_skill_level.value}")
        print(f"  Timeline: {training_plan.estimated_timeline_weeks} weeks")
        print(f"  Daily Time: {training_plan.daily_time_budget_minutes} minutes")
        
        print(f"\n🎯 Focus Areas:")
        for area in training_plan.focus_categories:
            print(f"  • {area.value.replace('_', ' ').title()}")
        
        print(f"\n💡 Training Recommendations:")
        for i, rec in enumerate(training_plan.recommendations[:3], 1):
            print(f"\n  {i}. {rec.title}")
            print(f"     Expected improvement: {rec.expected_improvement:.1%}")
            print(f"     Time investment: {rec.time_investment_minutes} minutes")
            print(f"     Difficulty: {rec.difficulty_level}")
            
            if rec.specific_actions:
                print(f"     First action: {rec.specific_actions[0]}")
        
        # Simulate training plan progress
        print(f"\n📊 Simulating Training Progress:")
        training_plan.update_progress()
        print(f"  Current completion: {training_plan.completion_percentage:.1%}")
        print(f"  Last updated: {training_plan.last_updated.strftime('%Y-%m-%d %H:%M')}")

def demonstrate_skill_benchmarking(results):
    """Demonstrate skill benchmarking against different levels"""
    print("\n🏆 SKILL BENCHMARKING DEMO")
    print("=" * 50)
    
    if not results:
        print("No results available for benchmarking demo")
        return
    
    latest_result = results[-1]
    skill_assessment = latest_result.skill_assessment
    
    print(f"📊 Skill Level Comparison:")
    print(f"  Current Level: {skill_assessment.overall_skill_level.value.title()}")
    
    # Show performance against each skill level
    benchmarks = latest_result.skill_benchmarks
    
    for skill_level in SkillLevel:
        level_data = benchmarks.get(skill_level, {})
        if level_data:
            print(f"\n  📈 vs {skill_level.value.title()} Level:")
            
            category_scores = []
            for category in MetricCategory:
                category_data = level_data.get(category, {})
                if category_data and 'percentile' in category_data:
                    score = category_data['percentile']
                    category_scores.append(score)
                    
                    status = "✅" if score >= 0.8 else "⚠️" if score >= 0.6 else "❌"
                    print(f"    {status} {category.value.replace('_', ' ').title()}: {score:.1%}")
            
            if category_scores:
                avg_score = sum(category_scores) / len(category_scores)
                overall_status = "✅ Ready" if avg_score >= 0.8 else "🔄 In Progress" if avg_score >= 0.6 else "❌ Needs Work"
                print(f"    Overall: {overall_status} ({avg_score:.1%})")

def main():
    """Main advanced usage demonstration"""
    print("🚀 Gaming Performance Analysis System - Advanced Usage Demo")
    print("=" * 70)
    
    try:
        # Step 1: Custom configuration
        config = demonstrate_custom_configuration()
        
        # Step 2: Initialize analyzer with custom config
        print(f"\n🔧 Initializing analyzer with custom configuration...")
        analyzer = PostGameAnalyzer(config)
        print("✅ Advanced analyzer initialized")
        
        # Step 3: Create sample session data
        print(f"\n📊 Creating sample session data...")
        sessions = create_player_session_data()
        print(f"✅ Created {len(sessions)} sample sessions")
        
        # Step 4: Batch processing
        results = demonstrate_batch_processing(analyzer, sessions)
        
        # Step 5: Progress tracking
        demonstrate_progress_tracking(analyzer, "advanced_player")
        
        # Step 6: Training plan management
        demonstrate_training_plan_management(results)
        
        # Step 7: Skill benchmarking
        demonstrate_skill_benchmarking(results)
        
        # Summary
        print(f"\n" + "="*70)
        print("🎉 ADVANCED DEMO COMPLETED SUCCESSFULLY")
        print("="*70)
        
        print(f"\n✅ Demonstrated Features:")
        print("  • Custom configuration setup")
        print("  • Batch processing of multiple sessions")
        print("  • Progress tracking and trend analysis")
        print("  • Training plan management")
        print("  • Skill level benchmarking")
        
        print(f"\n🎯 Key Takeaways:")
        print("  • System handles multiple sessions efficiently")
        print("  • Progress tracking provides valuable insights")
        print("  • Training plans adapt to player improvement")
        print("  • Benchmarking shows clear progression paths")
        
        print(f"\n🚀 Ready for Production:")
        print("  • Integrate with real replay data sources")
        print("  • Set up automated batch processing")
        print("  • Implement progress tracking dashboards")
        print("  • Create training plan management interfaces")
        
    except Exception as e:
        print(f"\n❌ Error in advanced demo: {e}")
        import traceback
        traceback.print_exc()
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
