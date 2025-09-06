"""
Recommendation Engine
====================

This module generates personalized improvement recommendations
based on skill assessment and performance analysis.
"""

import logging
from typing import Dict, List, Any
import uuid

from ..types.analysis_types import (
    ImprovementRecommendation, SkillAssessment, PerformanceReport,
    MetricCategory, SkillLevel, RecommendationPriority
)
from ..config.settings import AnalysisConfig

logger = logging.getLogger(__name__)

class RecommendationEngine:
    """Generates personalized improvement recommendations"""
    
    def __init__(self, config: AnalysisConfig):
        self.config = config
        self.recommendation_database = self._build_recommendation_database()
        logger.debug("RecommendationEngine initialized")
    
    def generate_recommendations(
        self, 
        performance_report: PerformanceReport, 
        skill_assessment: SkillAssessment
    ) -> List[ImprovementRecommendation]:
        """
        Generate personalized improvement recommendations
        
        Args:
            performance_report: Performance data from match
            skill_assessment: Skill assessment results
            
        Returns:
            List of prioritized improvement recommendations
        """
        logger.debug("Generating improvement recommendations")
        
        recommendations = []
        
        # Focus on weaknesses if configured to do so
        if self.config.focus_on_weaknesses:
            focus_categories = skill_assessment.weaknesses[:3]  # Top 3 weaknesses
        else:
            # Include all categories
            focus_categories = list(MetricCategory)
        
        # Generate recommendations for each focus category
        for category in focus_categories:
            category_recs = self._generate_category_recommendations(
                category, performance_report, skill_assessment
            )
            recommendations.extend(category_recs)
        
        # Sort by priority and expected improvement
        recommendations.sort(key=lambda x: (
            self._priority_to_numeric(x.priority),
            -x.expected_improvement
        ))
        
        # Limit to max recommendations
        max_recs = self.config.max_recommendations
        final_recommendations = recommendations[:max_recs]
        
        logger.debug(f"Generated {len(final_recommendations)} recommendations")
        return final_recommendations
    
    def _generate_category_recommendations(
        self,
        category: MetricCategory,
        performance_report: PerformanceReport,
        skill_assessment: SkillAssessment
    ) -> List[ImprovementRecommendation]:
        """Generate recommendations for a specific category"""
        
        category_templates = self.recommendation_database.get(category, [])
        if not category_templates:
            return []
        
        recommendations = []
        category_data = performance_report.get_category_metrics(category)
        
        # Get skill level for this category
        category_level = skill_assessment.category_levels.get(category, SkillLevel.BEGINNER)
        
        # Filter templates appropriate for skill level
        appropriate_templates = [
            template for template in category_templates
            if self._is_template_appropriate(template, category_level, category_data)
        ]
        
        # Create recommendations from templates
        for template in appropriate_templates[:2]:  # Max 2 per category
            recommendation = self._create_recommendation_from_template(
                template, category, category_data, skill_assessment
            )
            recommendations.append(recommendation)
        
        return recommendations
    
    def _is_template_appropriate(
        self, 
        template: Dict[str, Any], 
        skill_level: SkillLevel, 
        category_data: Dict[str, float]
    ) -> bool:
        """Check if a recommendation template is appropriate for current skill level"""
        
        # Check skill level requirements
        min_level = template.get('min_skill_level', SkillLevel.BEGINNER)
        max_level = template.get('max_skill_level', SkillLevel.EXPERT)
        
        skill_order = [SkillLevel.BEGINNER, SkillLevel.INTERMEDIATE, SkillLevel.ADVANCED, SkillLevel.EXPERT]
        
        if skill_order.index(skill_level) < skill_order.index(min_level):
            return False
        if skill_order.index(skill_level) > skill_order.index(max_level):
            return False
        
        # Check metric thresholds
        metric_requirements = template.get('metric_requirements', {})
        for metric_name, requirement in metric_requirements.items():
            current_value = category_data.get(metric_name, 0)
            
            if requirement.get('min_value') is not None:
                if current_value < requirement['min_value']:
                    return False
            
            if requirement.get('max_value') is not None:
                if current_value > requirement['max_value']:
                    return False
        
        return True
    
    def _create_recommendation_from_template(
        self,
        template: Dict[str, Any],
        category: MetricCategory,
        category_data: Dict[str, float],
        skill_assessment: SkillAssessment
    ) -> ImprovementRecommendation:
        """Create a recommendation from a template"""
        
        # Calculate expected improvement based on current performance
        base_improvement = template.get('base_improvement', 0.1)
        current_performance = self._calculate_category_performance(category_data)
        
        # Adjust improvement expectation based on current level
        improvement_multiplier = 1.0
        if current_performance < 0.3:
            improvement_multiplier = 1.5  # More improvement potential for low performers
        elif current_performance > 0.8:
            improvement_multiplier = 0.7  # Less improvement potential for high performers
        
        expected_improvement = base_improvement * improvement_multiplier
        
        # Determine priority based on weakness ranking
        if category in skill_assessment.weaknesses[:1]:
            priority = RecommendationPriority.HIGH
        elif category in skill_assessment.weaknesses[:2]:
            priority = RecommendationPriority.MEDIUM
        else:
            priority = RecommendationPriority.LOW
        
        # Adjust time investment based on skill level
        base_time = template.get('time_investment_minutes', 30)
        skill_level = skill_assessment.category_levels.get(category, SkillLevel.BEGINNER)
        
        time_multipliers = {
            SkillLevel.BEGINNER: 1.0,
            SkillLevel.INTERMEDIATE: 1.2,
            SkillLevel.ADVANCED: 1.4,
            SkillLevel.EXPERT: 1.6
        }
        
        adjusted_time = int(base_time * time_multipliers.get(skill_level, 1.0))
        
        return ImprovementRecommendation(
            id=str(uuid.uuid4()),
            priority=priority,
            category=category,
            title=template['title'],
            description=template['description'],
            specific_actions=template['actions'].copy(),
            expected_improvement=expected_improvement,
            time_investment_minutes=adjusted_time,
            difficulty_level=template.get('difficulty', 'medium'),
            prerequisites=template.get('prerequisites', []),
            related_metrics=template.get('related_metrics', [])
        )
    
    def _calculate_category_performance(self, category_data: Dict[str, float]) -> float:
        """Calculate overall performance score for a category"""
        if not category_data:
            return 0.0
        
        # Handle reaction time specially (lower is better)
        adjusted_values = []
        for key, value in category_data.items():
            if key == 'average_reaction_time':
                # Convert reaction time to score (200ms = 1.0, 400ms = 0.0)
                score = max(0, min(1, (400 - value) / 200))
                adjusted_values.append(score)
            else:
                adjusted_values.append(value)
        
        return sum(adjusted_values) / len(adjusted_values)
    
    def _priority_to_numeric(self, priority: RecommendationPriority) -> int:
        """Convert priority to numeric value for sorting"""
        priority_values = {
            RecommendationPriority.HIGH: 1,
            RecommendationPriority.MEDIUM: 2,
            RecommendationPriority.LOW: 3
        }
        return priority_values.get(priority, 2)
    
    def _build_recommendation_database(self) -> Dict[MetricCategory, List[Dict[str, Any]]]:
        """Build the database of recommendation templates"""
        return {
            MetricCategory.AIM_ACCURACY: [
                {
                    'title': 'Precision Aim Training',
                    'description': 'Improve overall accuracy through structured aim training exercises',
                    'actions': [
                        'Practice 15 minutes daily with aim trainers (Aim Lab, Kovaak\'s)',
                        'Focus on crosshair placement at head level',
                        'Practice micro-adjustments with lower sensitivity',
                        'Record and review missed shots to identify patterns'
                    ],
                    'base_improvement': 0.15,
                    'time_investment_minutes': 20,
                    'difficulty': 'medium',
                    'min_skill_level': SkillLevel.BEGINNER,
                    'max_skill_level': SkillLevel.EXPERT,
                    'metric_requirements': {
                        'overall_accuracy': {'max_value': 0.8}  # Don't recommend if already very accurate
                    },
                    'related_metrics': ['overall_accuracy', 'consistency_score']
                },
                {
                    'title': 'Headshot Accuracy Enhancement',
                    'description': 'Increase headshot percentage through targeted practice',
                    'actions': [
                        'Practice headshot-only drills in training mode',
                        'Focus on pre-aiming common angles at head level',
                        'Work on crosshair placement during movement',
                        'Practice flick shots to head level targets'
                    ],
                    'base_improvement': 0.12,
                    'time_investment_minutes': 15,
                    'difficulty': 'medium',
                    'min_skill_level': SkillLevel.BEGINNER,
                    'max_skill_level': SkillLevel.EXPERT,
                    'metric_requirements': {
                        'headshot_rate': {'max_value': 0.4}
                    },
                    'related_metrics': ['headshot_rate', 'first_shot_accuracy']
                },
                {
                    'title': 'Advanced Flick Shot Training',
                    'description': 'Master flick shots for quick target acquisition',
                    'actions': [
                        'Practice wide-angle flick shots in aim trainers',
                        'Work on muscle memory for common flick distances',
                        'Practice flick shots under time pressure',
                        'Focus on accuracy over speed initially'
                    ],
                    'base_improvement': 0.10,
                    'time_investment_minutes': 25,
                    'difficulty': 'hard',
                    'min_skill_level': SkillLevel.INTERMEDIATE,
                    'max_skill_level': SkillLevel.EXPERT,
                    'related_metrics': ['flick_accuracy', 'precision_under_pressure']
                }
            ],
            
            MetricCategory.POSITIONING: [
                {
                    'title': 'Tactical Positioning Mastery',
                    'description': 'Improve positioning for better survival and impact',
                    'actions': [
                        'Study map callouts and common angles',
                        'Practice holding different angles in training mode',
                        'Watch professional player positioning',
                        'Analyze your death positions and identify patterns'
                    ],
                    'base_improvement': 0.20,
                    'time_investment_minutes': 30,
                    'difficulty': 'medium',
                    'min_skill_level': SkillLevel.BEGINNER,
                    'max_skill_level': SkillLevel.EXPERT,
                    'related_metrics': ['safe_positioning_score', 'angle_advantage_score']
                },
                {
                    'title': 'Movement and Rotation Efficiency',
                    'description': 'Optimize movement patterns and rotations',
                    'actions': [
                        'Practice efficient rotation routes on each map',
                        'Work on movement techniques (strafing, peeking)',
                        'Study timing of rotations based on game state',
                        'Practice pre-aiming while moving'
                    ],
                    'base_improvement': 0.15,
                    'time_investment_minutes': 25,
                    'difficulty': 'medium',
                    'min_skill_level': SkillLevel.BEGINNER,
                    'max_skill_level': SkillLevel.EXPERT,
                    'related_metrics': ['rotation_efficiency', 'predictability_score']
                },
                {
                    'title': 'Advanced Map Control',
                    'description': 'Master advanced positioning concepts and map control',
                    'actions': [
                        'Study professional team positioning strategies',
                        'Practice crossfire setups with teammates',
                        'Learn advanced angle holding techniques',
                        'Master timing-based positioning plays'
                    ],
                    'base_improvement': 0.18,
                    'time_investment_minutes': 35,
                    'difficulty': 'hard',
                    'min_skill_level': SkillLevel.ADVANCED,
                    'max_skill_level': SkillLevel.EXPERT,
                    'related_metrics': ['crossfire_utilization', 'map_coverage_score']
                }
            ],
            
            MetricCategory.DECISION_MAKING: [
                {
                    'title': 'Strategic Decision Making',
                    'description': 'Improve decision quality in various game situations',
                    'actions': [
                        'Review your own gameplay recordings',
                        'Analyze decision points and alternative choices',
                        'Study professional match analysis videos',
                        'Practice decision-making scenarios in training'
                    ],
                    'base_improvement': 0.18,
                    'time_investment_minutes': 35,
                    'difficulty': 'medium',
                    'min_skill_level': SkillLevel.BEGINNER,
                    'max_skill_level': SkillLevel.EXPERT,
                    'related_metrics': ['engagement_decision_quality', 'situational_awareness']
                },
                {
                    'title': 'Risk Assessment Training',
                    'description': 'Improve risk evaluation and management in engagements',
                    'actions': [
                        'Practice identifying high-risk vs low-risk situations',
                        'Study when to engage vs when to disengage',
                        'Learn to evaluate opponent positioning before engaging',
                        'Practice escape routes and fallback positions'
                    ],
                    'base_improvement': 0.16,
                    'time_investment_minutes': 25,
                    'difficulty': 'medium',
                    'min_skill_level': SkillLevel.BEGINNER,
                    'max_skill_level': SkillLevel.EXPERT,
                    'related_metrics': ['risk_management_score', 'engagement_decision_quality']
                }
            ],
            
            MetricCategory.RESOURCE_MANAGEMENT: [
                {
                    'title': 'Economy Optimization',
                    'description': 'Improve resource allocation and economy management',
                    'actions': [
                        'Study optimal buy patterns for different situations',
                        'Practice resource conservation techniques',
                        'Learn when to invest vs when to save',
                        'Analyze cost-effectiveness of different strategies'
                    ],
                    'base_improvement': 0.14,
                    'time_investment_minutes': 20,
                    'difficulty': 'medium',
                    'min_skill_level': SkillLevel.BEGINNER,
                    'max_skill_level': SkillLevel.EXPERT,
                    'related_metrics': ['economy_efficiency', 'resource_prioritization']
                },
                {
                    'title': 'Utility Mastery',
                    'description': 'Maximize effectiveness of utility usage',
                    'actions': [
                        'Learn optimal utility lineups for each map',
                        'Practice utility timing and coordination',
                        'Study utility combinations and synergies',
                        'Analyze utility effectiveness in different scenarios'
                    ],
                    'base_improvement': 0.16,
                    'time_investment_minutes': 30,
                    'difficulty': 'medium',
                    'min_skill_level': SkillLevel.INTERMEDIATE,
                    'max_skill_level': SkillLevel.EXPERT,
                    'related_metrics': ['utility_efficiency', 'utility_decision_quality']
                }
            ],
            
            MetricCategory.MECHANICAL_SKILL: [
                {
                    'title': 'Reaction Time Enhancement',
                    'description': 'Improve reaction speed and response time',
                    'actions': [
                        'Practice reaction time drills with visual and audio cues',
                        'Use reaction time training websites daily',
                        'Optimize hardware setup (monitor, mouse, keyboard)',
                        'Practice pre-aiming to reduce reaction requirements'
                    ],
                    'base_improvement': 0.12,
                    'time_investment_minutes': 15,
                    'difficulty': 'easy',
                    'min_skill_level': SkillLevel.BEGINNER,
                    'max_skill_level': SkillLevel.EXPERT,
                    'metric_requirements': {
                        'average_reaction_time': {'min_value': 200}  # Only if reaction time needs improvement
                    },
                    'related_metrics': ['average_reaction_time', 'mechanical_consistency']
                },
                {
                    'title': 'Movement Technique Refinement',
                    'description': 'Master advanced movement techniques and efficiency',
                    'actions': [
                        'Practice advanced movement techniques (strafing, slide-jumping)',
                        'Work on movement accuracy while shooting',
                        'Learn counter-strafing and movement cancellation',
                        'Practice movement in various terrain types'
                    ],
                    'base_improvement': 0.14,
                    'time_investment_minutes': 25,
                    'difficulty': 'medium',
                    'min_skill_level': SkillLevel.INTERMEDIATE,
                    'max_skill_level': SkillLevel.EXPERT,
                    'related_metrics': ['movement_efficiency', 'input_precision']
                }
            ]
        }
