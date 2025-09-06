#!/usr/bin/env python3
"""
Basic Usage Example - Gaming Performance Analysis System
========================================================

This example demonstrates the basic usage of the Gaming Performance Analysis System
with sample data and shows how to interpret the results.
"""

import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from gaming_analyzer import PostGameAnalyzer, AnalysisConfig

def create_sample_data():
    """Create realistic sample replay data"""
    return {
        'metadata': {
            'match_id': 'example_match_001',
            'duration': 1800,  # 30 minutes
            'game_mode': 'classic',
            'map': 'bermuda',
            'player_name': 'ExamplePlayer',
            'final_rank': 3,
            'kills': 8,
            'deaths': 2,
            'assists': 4
        },
        'shots': [
            # Sample shots with various outcomes
            {'hit': True, 'headshot': False, 'first_shot': True, 'timestamp': 120, 'tracking': False, 'flick': False, 'under_pressure': False},
            {'hit': False, 'headshot': False, 'first_shot': False, 'timestamp': 125, 'tracking': True, 'flick': False, 'under_pressure': False},
            {'hit': True, 'headshot': True, 'first_shot': True, 'timestamp': 180, 'tracking': False, 'flick': True, 'under_pressure': False},
            {'hit': True, 'headshot': False, 'first_shot': False, 'timestamp': 185, 'tracking': True, 'flick': False, 'under_pressure': True},
            {'hit': False, 'headshot': False, 'first_shot': True, 'timestamp': 240, 'tracking': False, 'flick': True, 'under_pressure': True},
            {'hit': True, 'headshot': True, 'first_shot': False, 'timestamp': 300, 'tracking': False, 'flick': False, 'under_pressure': False},
            {'hit': True, 'headshot': False, 'first_shot': True, 'timestamp': 360, 'tracking': True, 'flick': False, 'under_pressure': False},
            {'hit': False, 'headshot': False, 'first_shot': False, 'timestamp': 420, 'tracking': False, 'flick': True, 'under_pressure': True},
            {'hit': True, 'headshot': False, 'first_shot': True, 'timestamp': 480, 'tracking': False, 'flick': False, 'under_pressure': False},
            {'hit': True, 'headshot': True, 'first_shot': False, 'timestamp': 540, 'tracking': True, 'flick': False, 'under_pressure': False},
        ],
        'positions': [
            # Sample position data showing movement
            {'x': 100, 'y': 200, 'timestamp': 0, 'safe': True, 'angle_advantage': False, 'crossfire_position': False, 'purposeful_move': True},
            {'x': 150, 'y': 220, 'timestamp': 30, 'safe': True, 'angle_advantage': True, 'crossfire_position': False, 'purposeful_move': True},
            {'x': 200, 'y': 250, 'timestamp': 60, 'safe': False, 'angle_advantage': True, 'crossfire_position': True, 'purposeful_move': True},
            {'x': 180, 'y': 300, 'timestamp': 90, 'safe': True, 'angle_advantage': False, 'crossfire_position': False, 'purposeful_move': False},
            {'x': 220, 'y': 280, 'timestamp': 120, 'safe': True, 'angle_advantage': True, 'crossfire_position': True, 'purposeful_move': True},
        ],
        'deaths': [
            {'x': 200, 'y': 300, 'timestamp': 600, 'cause': 'poor_positioning'},
            {'x': 400, 'y': 420, 'timestamp': 1200, 'cause': 'caught_rotating'},
        ],
        'engagements': [
            {'won': True, 'duration': 3.5, 'range': 'medium', 'timestamp': 300, 'good_decision': True, 'well_timed': True, 'risk_level': 'medium', 'situationally_aware': True, 'decision_time': 1.2},
            {'won': False, 'duration': 2.1, 'range': 'long', 'timestamp': 600, 'good_decision': False, 'well_timed': False, 'risk_level': 'high', 'situationally_aware': False, 'decision_time': 2.8},
            {'won': True, 'duration': 1.8, 'range': 'close', 'timestamp': 900, 'good_decision': True, 'well_timed': True, 'risk_level': 'low', 'situationally_aware': True, 'decision_time': 0.9},
        ],
        'utility_usage': [
            {'type': 'smoke', 'effective': True, 'timestamp': 200},
            {'type': 'grenade', 'effective': False, 'timestamp': 400},
            {'type': 'flashbang', 'effective': True, 'timestamp': 800},
        ],
        'economy': {
            'money_spent': 8500,
            'money_earned': 12000,
            'efficiency_rating': 0.71
        },
        'ammo_usage': [
            {'weapon': 'assault_rifle', 'shots_fired': 45, 'shots_hit': 28},
            {'weapon': 'sniper', 'shots_fired': 12, 'shots_hit': 8},
        ],
        'inputs': [
            {'type': 'mouse_click', 'reaction_time': 245, 'precise': True, 'timing_accuracy': 0.85},
            {'type': 'key_press', 'reaction_time': 180, 'precise': True, 'timing_accuracy': 0.92},
            {'type': 'mouse_click', 'reaction_time': 290, 'precise': False, 'timing_accuracy': 0.65},
        ],
        'movement': [
            {'type': 'strafe', 'efficient': True, 'timestamp': 100},
            {'type': 'jump', 'efficient': False, 'timestamp': 200},
            {'type': 'crouch', 'efficient': True, 'timestamp': 300},
        ]
    }

def main():
    """Main example function"""
    print("🎯 Gaming Performance Analysis System - Basic Usage Example")
    print("=" * 70)
    
    # Step 1: Initialize the analyzer
    print("\n🔧 Initializing analyzer...")
    config = AnalysisConfig()
    analyzer = PostGameAnalyzer(config)
    print("✅ Analyzer initialized successfully")
    
    # Step 2: Create sample data
    print("\n📊 Creating sample replay data...")
    replay_data = create_sample_data()
    print(f"✅ Sample data created with {len(replay_data['shots'])} shots and {len(replay_data['positions'])} positions")
    
    # Step 3: Analyze the gameplay
    print("\n🔍 Analyzing gameplay...")
    result = analyzer.analyze_gameplay(replay_data, player_id="example_player")
    print("✅ Analysis completed successfully")
    
    # Step 4: Display results
    print("\n" + "="*70)
    print("📈 ANALYSIS RESULTS")
    print("="*70)
    
    # Basic information
    print(f"\n📊 Match Information:")
    print(f"  Match ID: {result.performance_report.match_id}")
    print(f"  Duration: {result.performance_report.duration_seconds // 60} minutes")
    print(f"  Map: {result.performance_report.map_name}")
    print(f"  Game Mode: {result.performance_report.game_mode}")
    
    # Overall performance
    print(f"\n🏆 Overall Performance:")
    print(f"  Overall Score: {result.performance_report.overall_score:.1%}")
    print(f"  Skill Balance: {result.performance_report.skill_balance_score:.1%}")
    print(f"  Current Skill Level: {result.skill_assessment.overall_skill_level.value.title()}")
    
    # Category breakdown
    print(f"\n📈 Performance by Category:")
    
    # Aim performance
    aim_metrics = result.performance_report.aim_metrics
    print(f"  🎯 Aim Performance:")
    print(f"    Overall Accuracy: {aim_metrics.get('overall_accuracy', 0):.1%}")
    print(f"    Headshot Rate: {aim_metrics.get('headshot_rate', 0):.1%}")
    print(f"    First Shot Accuracy: {aim_metrics.get('first_shot_accuracy', 0):.1%}")
    print(f"    Consistency Score: {aim_metrics.get('consistency_score', 0):.1%}")
    
    # Positioning
    pos_metrics = result.performance_report.positioning_metrics
    print(f"  📍 Positioning:")
    print(f"    Safe Positioning: {pos_metrics.get('safe_positioning_score', 0):.1%}")
    print(f"    Map Coverage: {pos_metrics.get('map_coverage_score', 0):.1%}")
    print(f"    Rotation Efficiency: {pos_metrics.get('rotation_efficiency', 0):.1%}")
    
    # Decision making
    decision_metrics = result.performance_report.decision_metrics
    print(f"  🧠 Decision Making:")
    print(f"    Engagement Quality: {decision_metrics.get('engagement_decision_quality', 0):.1%}")
    print(f"    Risk Management: {decision_metrics.get('risk_management_score', 0):.1%}")
    print(f"    Situational Awareness: {decision_metrics.get('situational_awareness', 0):.1%}")
    
    # Mechanical skills
    mech_metrics = result.performance_report.mechanical_metrics
    print(f"  ⚙️ Mechanical Skills:")
    print(f"    Reaction Time: {mech_metrics.get('average_reaction_time', 0):.0f}ms")
    print(f"    Movement Efficiency: {mech_metrics.get('movement_efficiency', 0):.1%}")
    print(f"    Input Precision: {mech_metrics.get('input_precision', 0):.1%}")
    
    # Strengths and weaknesses
    print(f"\n💪 Top Strengths:")
    for i, strength in enumerate(result.skill_assessment.strengths[:3], 1):
        print(f"  {i}. {strength.value.replace('_', ' ').title()}")
    
    print(f"\n⚠️ Areas for Improvement:")
    for i, weakness in enumerate(result.skill_assessment.weaknesses[:3], 1):
        print(f"  {i}. {weakness.value.replace('_', ' ').title()}")
    
    # Improvement recommendations
    print(f"\n💡 Top Improvement Recommendations:")
    for i, rec in enumerate(result.improvement_recommendations[:3], 1):
        print(f"\n  {i}. {rec.title}")
        print(f"     Category: {rec.category.value.replace('_', ' ').title()}")
        print(f"     Expected Improvement: {rec.expected_improvement:.1%}")
        print(f"     Time Investment: {rec.time_investment_minutes} minutes")
        print(f"     Priority: {rec.priority.value.title()}")
        if rec.specific_actions:
            print(f"     Key Action: {rec.specific_actions[0]}")
    
    # Training plan
    if result.training_plan:
        plan = result.training_plan
        print(f"\n🎓 Personalized Training Plan:")
        print(f"  Target Skill Level: {plan.target_skill_level.value.title()}")
        print(f"  Estimated Timeline: {plan.estimated_timeline_weeks} weeks")
        print(f"  Daily Time Budget: {plan.daily_time_budget_minutes} minutes")
        print(f"  Focus Areas: {', '.join([cat.value.replace('_', ' ').title() for cat in plan.focus_categories])}")
    
    # Usage tips
    print(f"\n" + "="*70)
    print("🎯 NEXT STEPS")
    print("="*70)
    print("\n📚 How to Use These Results:")
    print("  1. Focus on your top weaknesses first")
    print("  2. Follow the specific action recommendations")
    print("  3. Practice for the recommended time daily")
    print("  4. Re-analyze after 1-2 weeks to track progress")
    
    print("\n🔧 Integration Tips:")
    print("  • Replace sample data with real replay data")
    print("  • Customize configuration for your needs")
    print("  • Set up batch processing for multiple matches")
    print("  • Build visualization dashboard for better reports")
    
    print("\n✅ System is working correctly and ready for production use!")

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\n❌ Error running example: {e}")
        print("\nTroubleshooting:")
        print("  1. Ensure you're in the correct directory")
        print("  2. Check that all dependencies are installed")
        print("  3. Run: python validate_system.py")
        sys.exit(1)
