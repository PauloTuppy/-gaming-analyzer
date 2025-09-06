#!/usr/bin/env python3
"""
Gaming Analyzer Demo Script
===========================

Demonstrates the core functionality of the Gaming Performance Analysis System
with sample data and generates a complete analysis report.
"""

import json
import sys
import os
from datetime import datetime, timedelta
from pathlib import Path

# Add the package to Python path
sys.path.insert(0, str(Path(__file__).parent))

def create_sample_replay_data():
    """Create realistic sample replay data for demonstration"""
    return {
        'metadata': {
            'match_id': 'demo_match_001',
            'duration': 1800,  # 30 minutes
            'game_mode': 'classic',
            'map': 'bermuda',
            'player_name': 'DemoPlayer',
            'final_rank': 3,
            'kills': 8,
            'deaths': 2,
            'assists': 4
        },
        'shots': [
            # Sample shot data with various scenarios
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
            # Add more shots for better statistics
            {'hit': True, 'headshot': False, 'first_shot': True, 'timestamp': 600, 'tracking': False, 'flick': False, 'under_pressure': False},
            {'hit': False, 'headshot': False, 'first_shot': False, 'timestamp': 660, 'tracking': True, 'flick': False, 'under_pressure': True},
            {'hit': True, 'headshot': False, 'first_shot': True, 'timestamp': 720, 'tracking': False, 'flick': True, 'under_pressure': False},
            {'hit': True, 'headshot': True, 'first_shot': False, 'timestamp': 780, 'tracking': False, 'flick': False, 'under_pressure': False},
            {'hit': False, 'headshot': False, 'first_shot': True, 'timestamp': 840, 'tracking': False, 'flick': True, 'under_pressure': True},
        ],
        'positions': [
            # Sample position data showing movement patterns
            {'x': 100, 'y': 200, 'timestamp': 0, 'safe': True, 'angle_advantage': False, 'crossfire_position': False, 'purposeful_move': True},
            {'x': 150, 'y': 220, 'timestamp': 30, 'safe': True, 'angle_advantage': True, 'crossfire_position': False, 'purposeful_move': True},
            {'x': 200, 'y': 250, 'timestamp': 60, 'safe': False, 'angle_advantage': True, 'crossfire_position': True, 'purposeful_move': True},
            {'x': 180, 'y': 300, 'timestamp': 90, 'safe': True, 'angle_advantage': False, 'crossfire_position': False, 'purposeful_move': False},
            {'x': 220, 'y': 280, 'timestamp': 120, 'safe': True, 'angle_advantage': True, 'crossfire_position': True, 'purposeful_move': True},
            {'x': 300, 'y': 350, 'timestamp': 150, 'safe': False, 'angle_advantage': False, 'crossfire_position': False, 'purposeful_move': True},
            {'x': 280, 'y': 400, 'timestamp': 180, 'safe': True, 'angle_advantage': True, 'crossfire_position': False, 'purposeful_move': True},
            {'x': 350, 'y': 380, 'timestamp': 210, 'safe': True, 'angle_advantage': False, 'crossfire_position': True, 'purposeful_move': True},
            {'x': 400, 'y': 420, 'timestamp': 240, 'safe': False, 'angle_advantage': True, 'crossfire_position': False, 'purposeful_move': False},
            {'x': 380, 'y': 450, 'timestamp': 270, 'safe': True, 'angle_advantage': True, 'crossfire_position': True, 'purposeful_move': True},
        ],
        'deaths': [
            {'x': 200, 'y': 300, 'timestamp': 600, 'cause': 'poor_positioning'},
            {'x': 400, 'y': 420, 'timestamp': 1200, 'cause': 'caught_rotating'},
        ],
        'engagements': [
            {'won': True, 'duration': 3.5, 'range': 'medium', 'timestamp': 300, 'good_decision': True, 'well_timed': True, 'risk_level': 'medium', 'situationally_aware': True, 'decision_time': 1.2},
            {'won': False, 'duration': 2.1, 'range': 'long', 'timestamp': 600, 'good_decision': False, 'well_timed': False, 'risk_level': 'high', 'situationally_aware': False, 'decision_time': 2.8},
            {'won': True, 'duration': 1.8, 'range': 'close', 'timestamp': 900, 'good_decision': True, 'well_timed': True, 'risk_level': 'low', 'situationally_aware': True, 'decision_time': 0.9},
            {'won': True, 'duration': 4.2, 'range': 'medium', 'timestamp': 1200, 'good_decision': True, 'well_timed': False, 'risk_level': 'medium', 'situationally_aware': True, 'decision_time': 1.5},
            {'won': False, 'duration': 3.0, 'range': 'long', 'timestamp': 1500, 'good_decision': False, 'well_timed': True, 'risk_level': 'high', 'situationally_aware': False, 'decision_time': 2.2},
        ],
        'utility_usage': [
            {'type': 'smoke', 'effective': True, 'timestamp': 200},
            {'type': 'grenade', 'effective': False, 'timestamp': 400},
            {'type': 'flashbang', 'effective': True, 'timestamp': 800},
            {'type': 'smoke', 'effective': True, 'timestamp': 1000},
            {'type': 'grenade', 'effective': True, 'timestamp': 1400},
        ],
        'economy': {
            'money_spent': 8500,
            'money_earned': 12000,
            'efficiency_rating': 0.71
        },
        'ammo_usage': [
            {'weapon': 'assault_rifle', 'shots_fired': 45, 'shots_hit': 28},
            {'weapon': 'sniper', 'shots_fired': 12, 'shots_hit': 8},
            {'weapon': 'pistol', 'shots_fired': 8, 'shots_hit': 3},
        ],
        'inputs': [
            {'type': 'mouse_click', 'reaction_time': 245, 'precise': True, 'timing_accuracy': 0.85},
            {'type': 'key_press', 'reaction_time': 180, 'precise': True, 'timing_accuracy': 0.92},
            {'type': 'mouse_click', 'reaction_time': 290, 'precise': False, 'timing_accuracy': 0.65},
            {'type': 'key_press', 'reaction_time': 220, 'precise': True, 'timing_accuracy': 0.88},
            {'type': 'mouse_click', 'reaction_time': 260, 'precise': True, 'timing_accuracy': 0.78},
        ],
        'movement': [
            {'type': 'strafe', 'efficient': True, 'timestamp': 100},
            {'type': 'jump', 'efficient': False, 'timestamp': 200},
            {'type': 'crouch', 'efficient': True, 'timestamp': 300},
            {'type': 'strafe', 'efficient': True, 'timestamp': 400},
            {'type': 'slide', 'efficient': True, 'timestamp': 500},
        ]
    }

def print_analysis_summary(analysis_result):
    """Print a formatted summary of the analysis results"""
    print("\n" + "="*60)
    print("🎯 GAMING PERFORMANCE ANALYSIS REPORT")
    print("="*60)
    
    # Basic info
    print(f"\n📊 Match Information:")
    print(f"  Match ID: {analysis_result.performance_report.match_id}")
    print(f"  Duration: {analysis_result.performance_report.duration_seconds // 60} minutes")
    print(f"  Map: {analysis_result.performance_report.map_name}")
    print(f"  Game Mode: {analysis_result.performance_report.game_mode}")
    
    # Overall scores
    print(f"\n🏆 Overall Performance:")
    print(f"  Overall Score: {analysis_result.performance_report.overall_score:.1%}")
    print(f"  Skill Balance: {analysis_result.performance_report.skill_balance_score:.1%}")
    print(f"  Current Level: {analysis_result.skill_assessment.overall_skill_level.value.title()}")
    
    # Category breakdown
    print(f"\n📈 Performance by Category:")
    
    # Aim metrics
    aim_metrics = analysis_result.performance_report.aim_metrics
    print(f"  🎯 Aim Performance:")
    print(f"    Overall Accuracy: {aim_metrics.get('overall_accuracy', 0):.1%}")
    print(f"    Headshot Rate: {aim_metrics.get('headshot_rate', 0):.1%}")
    print(f"    First Shot Accuracy: {aim_metrics.get('first_shot_accuracy', 0):.1%}")
    print(f"    Consistency: {aim_metrics.get('consistency_score', 0):.1%}")
    
    # Positioning metrics
    pos_metrics = analysis_result.performance_report.positioning_metrics
    print(f"  📍 Positioning:")
    print(f"    Safe Positioning: {pos_metrics.get('safe_positioning_score', 0):.1%}")
    print(f"    Map Coverage: {pos_metrics.get('map_coverage_score', 0):.1%}")
    print(f"    Rotation Efficiency: {pos_metrics.get('rotation_efficiency', 0):.1%}")
    
    # Decision making
    decision_metrics = analysis_result.performance_report.decision_metrics
    print(f"  🧠 Decision Making:")
    print(f"    Engagement Quality: {decision_metrics.get('engagement_decision_quality', 0):.1%}")
    print(f"    Risk Management: {decision_metrics.get('risk_management_score', 0):.1%}")
    print(f"    Situational Awareness: {decision_metrics.get('situational_awareness', 0):.1%}")
    
    # Mechanical skills
    mech_metrics = analysis_result.performance_report.mechanical_metrics
    print(f"  ⚙️ Mechanical Skills:")
    print(f"    Reaction Time: {mech_metrics.get('average_reaction_time', 0):.0f}ms")
    print(f"    Movement Efficiency: {mech_metrics.get('movement_efficiency', 0):.1%}")
    print(f"    Input Precision: {mech_metrics.get('input_precision', 0):.1%}")
    
    # Strengths and weaknesses
    print(f"\n💪 Strengths:")
    for strength in analysis_result.skill_assessment.strengths[:3]:
        print(f"  • {strength.value.replace('_', ' ').title()}")
    
    print(f"\n⚠️ Areas for Improvement:")
    for weakness in analysis_result.skill_assessment.weaknesses[:3]:
        print(f"  • {weakness.value.replace('_', ' ').title()}")
    
    # Top recommendations
    print(f"\n💡 Top Improvement Recommendations:")
    for i, rec in enumerate(analysis_result.improvement_recommendations[:3], 1):
        print(f"  {i}. {rec.title}")
        print(f"     Category: {rec.category.value.replace('_', ' ').title()}")
        print(f"     Expected Improvement: {rec.expected_improvement:.1%}")
        print(f"     Time Investment: {rec.time_investment_minutes} minutes")
        print(f"     Priority: {rec.priority.value.title()}")
        if rec.specific_actions:
            print(f"     Key Action: {rec.specific_actions[0]}")
        print()
    
    # Training plan
    if analysis_result.training_plan:
        plan = analysis_result.training_plan
        print(f"🎓 Training Plan:")
        print(f"  Target Level: {plan.target_skill_level.value.title()}")
        print(f"  Estimated Timeline: {plan.estimated_timeline_weeks} weeks")
        print(f"  Daily Time Budget: {plan.daily_time_budget_minutes} minutes")
        print(f"  Focus Areas: {', '.join([cat.value.replace('_', ' ').title() for cat in plan.focus_categories])}")

def main():
    """Main demo function"""
    print("🚀 Gaming Performance Analysis System - Demo")
    print("=" * 50)
    
    try:
        # Import the analyzer (this will test our imports)
        from gaming_analyzer.core.analyzer import PostGameAnalyzer
        from gaming_analyzer.config.settings import AnalysisConfig
        
        print("✅ Successfully imported analyzer components")
        
        # Create sample data
        print("📊 Creating sample replay data...")
        replay_data = create_sample_replay_data()
        print(f"✅ Created sample data with {len(replay_data['shots'])} shots, {len(replay_data['positions'])} positions")
        
        # Initialize analyzer
        print("🔧 Initializing analyzer...")
        config = AnalysisConfig()
        analyzer = PostGameAnalyzer(config)
        print("✅ Analyzer initialized successfully")
        
        # Perform analysis
        print("🔍 Analyzing gameplay...")
        analysis_result = analyzer.analyze_gameplay(replay_data, player_id="demo_player")
        print("✅ Analysis completed successfully")
        
        # Print results
        print_analysis_summary(analysis_result)
        
        # Save results to file
        output_file = "demo_analysis_result.json"
        print(f"\n💾 Saving detailed results to {output_file}...")
        
        # Convert result to JSON-serializable format
        result_dict = {
            'analysis_id': analysis_result.analysis_id,
            'timestamp': analysis_result.timestamp.isoformat(),
            'player_id': analysis_result.player_id,
            'performance_report': {
                'match_id': analysis_result.performance_report.match_id,
                'overall_score': analysis_result.performance_report.overall_score,
                'skill_balance_score': analysis_result.performance_report.skill_balance_score,
                'aim_metrics': analysis_result.performance_report.aim_metrics,
                'positioning_metrics': analysis_result.performance_report.positioning_metrics,
                'decision_metrics': analysis_result.performance_report.decision_metrics,
                'mechanical_metrics': analysis_result.performance_report.mechanical_metrics,
            },
            'skill_assessment': {
                'overall_skill_level': analysis_result.skill_assessment.overall_skill_level.value,
                'strengths': [s.value for s in analysis_result.skill_assessment.strengths],
                'weaknesses': [w.value for w in analysis_result.skill_assessment.weaknesses],
                'skill_balance_score': analysis_result.skill_assessment.skill_balance_score
            },
            'recommendations_count': len(analysis_result.improvement_recommendations),
            'training_plan': {
                'target_level': analysis_result.training_plan.target_skill_level.value if analysis_result.training_plan else None,
                'estimated_weeks': analysis_result.training_plan.estimated_timeline_weeks if analysis_result.training_plan else None,
                'daily_minutes': analysis_result.training_plan.daily_time_budget_minutes if analysis_result.training_plan else None
            }
        }
        
        with open(output_file, 'w') as f:
            json.dump(result_dict, f, indent=2)
        
        print(f"✅ Results saved to {output_file}")
        
        print("\n🎉 Demo completed successfully!")
        print("\nNext steps:")
        print("  1. Review the detailed analysis above")
        print("  2. Check the saved JSON file for complete data")
        print("  3. Try modifying the sample data to see different results")
        print("  4. Implement the visualization dashboard for better reports")
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("Make sure all required modules are properly installed")
        return 1
    except Exception as e:
        print(f"❌ Error during analysis: {e}")
        import traceback
        traceback.print_exc()
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
