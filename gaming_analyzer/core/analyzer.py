"""
Core Analysis Engine - PostGameAnalyzer
=======================================

Main analyzer class that coordinates all analysis components and provides
the primary interface for gameplay analysis.
"""

import uuid
import logging
from datetime import datetime
from typing import Dict, List, Optional, Any

from ..types.analysis_types import (
    AnalysisResult, PerformanceReport, SkillAssessment, 
    ImprovementRecommendation, ProgressTrend, TrainingPlan,
    MetricCategory, SkillLevel, TrendDirection
)
from ..config.settings import AnalysisConfig, get_config
from .metrics import PerformanceMetrics
from .skill_assessment import SkillAssessor
from .recommendations import RecommendationEngine

logger = logging.getLogger(__name__)

class PostGameAnalyzer:
    """
    Main analyzer class that coordinates all analysis components.
    
    This class provides the primary interface for analyzing gameplay data
    and generating comprehensive performance reports with recommendations.
    """
    
    def __init__(self, config: Optional[AnalysisConfig] = None):
        """
        Initialize the analyzer with configuration.
        
        Args:
            config: Optional configuration object. If None, loads default config.
        """
        self.config = config or get_config()
        self.metrics_calculator = PerformanceMetrics(self.config)
        self.skill_assessor = SkillAssessor(self.config)
        self.recommendation_engine = RecommendationEngine(self.config)
        
        # Analysis history for trend tracking
        self.analysis_history: List[AnalysisResult] = []
        
        logger.info("PostGameAnalyzer initialized")
    
    def analyze_gameplay(self, replay_data: Dict[str, Any], player_id: str = None) -> AnalysisResult:
        """
        Analyze complete gameplay data to identify improvement areas.
        
        Args:
            replay_data: Complete replay data from a finished match
            player_id: Optional player identifier for tracking
            
        Returns:
            AnalysisResult: Comprehensive analysis with performance report and recommendations
        """
        logger.info(f"Starting gameplay analysis for player: {player_id}")
        
        # Generate unique analysis ID
        analysis_id = str(uuid.uuid4())
        timestamp = datetime.now()
        
        try:
            # Step 1: Calculate performance metrics
            logger.debug("Calculating performance metrics")
            performance_report = self._create_performance_report(replay_data)
            
            # Step 2: Assess skill levels
            logger.debug("Assessing skill levels")
            skill_assessment = self.skill_assessor.assess_skills(performance_report)
            
            # Step 3: Generate improvement recommendations
            logger.debug("Generating recommendations")
            recommendations = self.recommendation_engine.generate_recommendations(
                performance_report, skill_assessment
            )
            
            # Step 4: Calculate progress trends (if historical data available)
            logger.debug("Calculating progress trends")
            progress_trends = self._calculate_progress_trends(performance_report, player_id)
            
            # Step 5: Create training plan
            logger.debug("Creating training plan")
            training_plan = self._create_training_plan(
                skill_assessment, recommendations, player_id
            )
            
            # Step 6: Compile complete analysis result
            analysis_result = AnalysisResult(
                analysis_id=analysis_id,
                timestamp=timestamp,
                player_id=player_id or "anonymous",
                performance_report=performance_report,
                skill_assessment=skill_assessment,
                improvement_recommendations=recommendations,
                progress_trends=progress_trends,
                skill_benchmarks=self.skill_assessor.get_benchmarks(),
                training_plan=training_plan,
                config_used=self.config.to_dict()
            )
            
            # Store in history for future trend analysis
            self.analysis_history.append(analysis_result)
            
            logger.info(f"Analysis completed successfully: {analysis_id}")
            return analysis_result
            
        except Exception as e:
            logger.error(f"Analysis failed: {str(e)}")
            raise
    
    def _create_performance_report(self, replay_data: Dict[str, Any]) -> PerformanceReport:
        """Create detailed performance report from replay data"""
        metadata = replay_data.get('metadata', {})
        
        # Calculate metrics for each category
        aim_metrics = self.metrics_calculator.calculate_aim_metrics(replay_data)
        positioning_metrics = self.metrics_calculator.calculate_positioning_metrics(replay_data)
        decision_metrics = self.metrics_calculator.calculate_decision_metrics(replay_data)
        resource_metrics = self.metrics_calculator.calculate_resource_metrics(replay_data)
        mechanical_metrics = self.metrics_calculator.calculate_mechanical_metrics(replay_data)
        
        # Calculate overall scores
        overall_score = self._calculate_overall_score({
            'aim': aim_metrics,
            'positioning': positioning_metrics,
            'decision': decision_metrics,
            'resource': resource_metrics,
            'mechanical': mechanical_metrics
        })
        
        skill_balance_score = self._calculate_skill_balance_score({
            'aim': aim_metrics,
            'positioning': positioning_metrics,
            'decision': decision_metrics,
            'resource': resource_metrics,
            'mechanical': mechanical_metrics
        })
        
        return PerformanceReport(
            match_id=metadata.get('match_id', str(uuid.uuid4())),
            timestamp=datetime.now(),
            duration_seconds=metadata.get('duration', 0),
            game_mode=metadata.get('game_mode', 'unknown'),
            map_name=metadata.get('map', 'unknown'),
            aim_metrics=aim_metrics,
            positioning_metrics=positioning_metrics,
            decision_metrics=decision_metrics,
            resource_metrics=resource_metrics,
            mechanical_metrics=mechanical_metrics,
            overall_score=overall_score,
            skill_balance_score=skill_balance_score
        )
    
    def _calculate_overall_score(self, category_metrics: Dict[str, Dict[str, float]]) -> float:
        """Calculate overall performance score across all categories"""
        category_scores = []
        
        for category, metrics in category_metrics.items():
            if metrics:
                # Calculate average score for this category
                numeric_values = [v for v in metrics.values() if isinstance(v, (int, float))]
                if numeric_values:
                    # Handle reaction time (lower is better)
                    if category == 'mechanical' and 'average_reaction_time' in metrics:
                        # Convert reaction time to score (lower time = higher score)
                        reaction_time = metrics['average_reaction_time']
                        reaction_score = max(0, min(1, (400 - reaction_time) / 200))  # 200ms = 1.0, 400ms = 0.0
                        # Replace reaction time with score for averaging
                        adjusted_values = [v if k != 'average_reaction_time' else reaction_score 
                                         for k, v in metrics.items() if isinstance(v, (int, float))]
                        category_score = sum(adjusted_values) / len(adjusted_values)
                    else:
                        category_score = sum(numeric_values) / len(numeric_values)
                    
                    category_scores.append(category_score)
        
        return sum(category_scores) / len(category_scores) if category_scores else 0.0
    
    def _calculate_skill_balance_score(self, category_metrics: Dict[str, Dict[str, float]]) -> float:
        """Calculate how balanced the player's skills are across categories"""
        category_scores = []
        
        for category, metrics in category_metrics.items():
            if metrics:
                numeric_values = [v for v in metrics.values() if isinstance(v, (int, float))]
                if numeric_values:
                    if category == 'mechanical' and 'average_reaction_time' in metrics:
                        # Convert reaction time to score
                        reaction_time = metrics['average_reaction_time']
                        reaction_score = max(0, min(1, (400 - reaction_time) / 200))
                        adjusted_values = [v if k != 'average_reaction_time' else reaction_score 
                                         for k, v in metrics.items() if isinstance(v, (int, float))]
                        category_score = sum(adjusted_values) / len(adjusted_values)
                    else:
                        category_score = sum(numeric_values) / len(numeric_values)
                    
                    category_scores.append(category_score)
        
        if len(category_scores) < 2:
            return 1.0  # Perfect balance if only one category
        
        # Calculate coefficient of variation (lower = more balanced)
        mean_score = sum(category_scores) / len(category_scores)
        variance = sum((score - mean_score) ** 2 for score in category_scores) / len(category_scores)
        std_dev = variance ** 0.5
        
        if mean_score == 0:
            return 0.0
        
        cv = std_dev / mean_score
        # Convert to balance score (0 = unbalanced, 1 = perfectly balanced)
        balance_score = max(0, 1 - cv)
        
        return balance_score
    
    def _calculate_progress_trends(self, current_report: PerformanceReport, player_id: str) -> List[ProgressTrend]:
        """Calculate progress trends based on historical data"""
        if not player_id:
            return []
        
        # Get historical data for this player
        player_history = [
            analysis for analysis in self.analysis_history 
            if analysis.player_id == player_id
        ]
        
        if len(player_history) < self.config.min_sessions_for_trends:
            return []
        
        trends = []
        
        # Calculate trends for each metric category
        for category in MetricCategory:
            category_name = category.value
            
            # Get historical scores for this category
            historical_scores = []
            for analysis in player_history:
                category_metrics = analysis.performance_report.get_category_metrics(category)
                if category_metrics:
                    # Calculate composite score for this category
                    numeric_values = [v for v in category_metrics.values() if isinstance(v, (int, float))]
                    if numeric_values:
                        if category == MetricCategory.MECHANICAL_SKILL and 'average_reaction_time' in category_metrics:
                            # Handle reaction time specially
                            reaction_time = category_metrics['average_reaction_time']
                            reaction_score = max(0, min(1, (400 - reaction_time) / 200))
                            adjusted_values = [v if k != 'average_reaction_time' else reaction_score 
                                             for k, v in category_metrics.items() if isinstance(v, (int, float))]
                            composite_score = sum(adjusted_values) / len(adjusted_values)
                        else:
                            composite_score = sum(numeric_values) / len(numeric_values)
                        
                        historical_scores.append(composite_score)
            
            # Add current score
            current_metrics = current_report.get_category_metrics(category)
            if current_metrics:
                numeric_values = [v for v in current_metrics.values() if isinstance(v, (int, float))]
                if numeric_values:
                    if category == MetricCategory.MECHANICAL_SKILL and 'average_reaction_time' in current_metrics:
                        reaction_time = current_metrics['average_reaction_time']
                        reaction_score = max(0, min(1, (400 - reaction_time) / 200))
                        adjusted_values = [v if k != 'average_reaction_time' else reaction_score 
                                         for k, v in current_metrics.items() if isinstance(v, (int, float))]
                        current_score = sum(adjusted_values) / len(adjusted_values)
                    else:
                        current_score = sum(numeric_values) / len(numeric_values)
                    
                    historical_scores.append(current_score)
            
            if len(historical_scores) >= 3:
                # Calculate trend
                trend_direction = self._calculate_trend_direction(historical_scores)
                improvement_rate = self._calculate_improvement_rate(historical_scores)
                
                trend = ProgressTrend(
                    category=category,
                    metric_name=f"{category_name}_composite",
                    trend_direction=trend_direction,
                    improvement_rate=improvement_rate,
                    recent_scores=historical_scores[-5:],  # Last 5 scores
                    confidence_level=min(len(historical_scores) / 10, 1.0),
                    sessions_analyzed=len(historical_scores)
                )
                
                trends.append(trend)
        
        return trends
    
    def _calculate_trend_direction(self, scores: List[float]) -> TrendDirection:
        """Calculate trend direction from historical scores"""
        if len(scores) < 3:
            return TrendDirection.INSUFFICIENT_DATA
        
        # Use linear regression to determine trend
        x = list(range(len(scores)))
        n = len(scores)
        
        sum_x = sum(x)
        sum_y = sum(scores)
        sum_xy = sum(x[i] * scores[i] for i in range(n))
        sum_x2 = sum(xi * xi for xi in x)
        
        # Calculate slope
        slope = (n * sum_xy - sum_x * sum_y) / (n * sum_x2 - sum_x * sum_x)
        
        # Determine trend based on slope
        if slope > 0.01:  # Significant positive trend
            return TrendDirection.IMPROVING
        elif slope < -0.01:  # Significant negative trend
            return TrendDirection.DECLINING
        else:
            return TrendDirection.STABLE
    
    def _calculate_improvement_rate(self, scores: List[float]) -> float:
        """Calculate rate of improvement per session"""
        if len(scores) < 2:
            return 0.0
        
        first_score = scores[0]
        last_score = scores[-1]
        sessions = len(scores) - 1
        
        if first_score == 0:
            return 0.0
        
        total_improvement = (last_score - first_score) / first_score
        return total_improvement / sessions if sessions > 0 else 0.0
    
    def _create_training_plan(
        self, 
        skill_assessment: SkillAssessment, 
        recommendations: List[ImprovementRecommendation],
        player_id: str
    ) -> TrainingPlan:
        """Create a personalized training plan"""
        # Determine target skill level (next level up)
        current_level = skill_assessment.overall_skill_level
        skill_levels = list(SkillLevel)
        current_index = skill_levels.index(current_level)
        
        if current_index < len(skill_levels) - 1:
            target_level = skill_levels[current_index + 1]
        else:
            target_level = current_level  # Already at max level
        
        # Focus on top weakness categories
        focus_categories = skill_assessment.weaknesses[:3]
        
        # Estimate timeline based on current level and weaknesses
        estimated_weeks = self._estimate_training_timeline(current_level, len(focus_categories))
        
        # Default daily time budget (can be customized)
        daily_time_budget = 45  # minutes
        
        return TrainingPlan(
            player_id=player_id or "anonymous",
            created_date=datetime.now(),
            target_skill_level=target_level,
            focus_categories=focus_categories,
            recommendations=recommendations,
            estimated_timeline_weeks=estimated_weeks,
            daily_time_budget_minutes=daily_time_budget
        )
    
    def _estimate_training_timeline(self, current_level: SkillLevel, num_focus_areas: int) -> int:
        """Estimate training timeline in weeks"""
        base_weeks = {
            SkillLevel.BEGINNER: 8,
            SkillLevel.INTERMEDIATE: 12,
            SkillLevel.ADVANCED: 16,
            SkillLevel.EXPERT: 20
        }
        
        base_time = base_weeks.get(current_level, 12)
        
        # Adjust based on number of focus areas
        adjustment_factor = 1 + (num_focus_areas - 1) * 0.3
        
        return int(base_time * adjustment_factor)
    
    def get_player_progress(self, player_id: str, sessions: int = 10) -> Dict[str, Any]:
        """Get progress analysis for a specific player"""
        player_history = [
            analysis for analysis in self.analysis_history 
            if analysis.player_id == player_id
        ][-sessions:]
        
        if len(player_history) < 2:
            return {
                'message': 'Need at least 2 sessions for progress analysis',
                'sessions_available': len(player_history)
            }
        
        # Calculate overall progress
        first_analysis = player_history[0]
        latest_analysis = player_history[-1]
        
        overall_improvement = (
            latest_analysis.performance_report.overall_score - 
            first_analysis.performance_report.overall_score
        )
        
        # Get trend information
        trends = {}
        if latest_analysis.progress_trends:
            for trend in latest_analysis.progress_trends:
                trends[trend.category.value] = {
                    'direction': trend.trend_direction.value,
                    'improvement_rate': trend.improvement_rate,
                    'confidence': trend.confidence_level
                }
        
        return {
            'sessions_analyzed': len(player_history),
            'overall_improvement': overall_improvement,
            'current_skill_level': latest_analysis.skill_assessment.overall_skill_level.value,
            'trends': trends,
            'recommendations_completed': self._count_completed_recommendations(player_history),
            'training_plan_progress': self._get_training_plan_progress(latest_analysis.training_plan)
        }
    
    def _count_completed_recommendations(self, player_history: List[AnalysisResult]) -> int:
        """Count how many recommendations have been marked as completed"""
        completed = 0
        for analysis in player_history:
            if analysis.training_plan:
                for rec in analysis.training_plan.recommendations:
                    if rec.completion_status >= 0.8:  # 80% completion threshold
                        completed += 1
        return completed
    
    def _get_training_plan_progress(self, training_plan: Optional[TrainingPlan]) -> Dict[str, Any]:
        """Get training plan progress information"""
        if not training_plan:
            return {'status': 'no_plan'}
        
        return {
            'completion_percentage': training_plan.completion_percentage,
            'weeks_elapsed': (datetime.now() - training_plan.created_date).days // 7,
            'estimated_weeks_remaining': max(0, training_plan.estimated_timeline_weeks - 
                                           (datetime.now() - training_plan.created_date).days // 7),
            'focus_categories': [cat.value for cat in training_plan.focus_categories],
            'daily_time_budget': training_plan.daily_time_budget_minutes
        }
