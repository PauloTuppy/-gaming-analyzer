"""
Skill Assessment Module
======================

This module handles skill level assessment and benchmarking
against different skill tiers.
"""

import logging
from typing import Dict, List, Any

from ..types.analysis_types import (
    SkillAssessment, SkillMetric, PerformanceReport,
    SkillLevel, MetricCategory, TrendDirection
)
from ..config.settings import AnalysisConfig, get_benchmarks

logger = logging.getLogger(__name__)

class SkillAssessor:
    """Assesses player skill levels across different categories"""
    
    def __init__(self, config: AnalysisConfig):
        self.config = config
        self.benchmarks = get_benchmarks()
        logger.debug("SkillAssessor initialized")
    
    def assess_skills(self, performance_report: PerformanceReport) -> SkillAssessment:
        """
        Assess overall skill level based on performance report
        
        Args:
            performance_report: Performance data from a match
            
        Returns:
            SkillAssessment: Complete skill assessment with levels and metrics
        """
        logger.debug("Starting skill assessment")
        
        # Calculate skill metrics for each category
        skill_metrics = []
        category_levels = {}
        
        # Assess each category
        for category in MetricCategory:
            category_metrics = self._assess_category_skill(category, performance_report)
            skill_metrics.extend(category_metrics)
            
            # Determine skill level for this category
            if category_metrics:
                avg_percentile = sum(m.percentile for m in category_metrics) / len(category_metrics)
                category_level = self._percentile_to_skill_level(avg_percentile)
                category_levels[category] = category_level
        
        # Determine overall skill level
        overall_skill_level = self._calculate_overall_skill_level(category_levels)
        
        # Identify strengths and weaknesses
        strengths, weaknesses = self._identify_strengths_weaknesses(category_levels, skill_metrics)
        
        # Calculate skill balance
        skill_balance_score = self._calculate_skill_balance(category_levels)
        
        # Calculate improvement potential
        improvement_potential = self._calculate_improvement_potential(skill_metrics)
        
        return SkillAssessment(
            overall_skill_level=overall_skill_level,
            category_levels=category_levels,
            skill_metrics=skill_metrics,
            strengths=strengths,
            weaknesses=weaknesses,
            skill_balance_score=skill_balance_score,
            improvement_potential=improvement_potential
        )
    
    def _assess_category_skill(self, category: MetricCategory, performance_report: PerformanceReport) -> List[SkillMetric]:
        """Assess skill for a specific category"""
        category_data = performance_report.get_category_metrics(category)
        
        if not category_data:
            logger.warning(f"No data available for category: {category.value}")
            return []
        
        skill_metrics = []
        
        for metric_name, value in category_data.items():
            if not isinstance(value, (int, float)):
                continue
            
            # Calculate percentile against benchmarks
            percentile = self._calculate_percentile(category, metric_name, value)
            
            # Create skill metric
            skill_metric = SkillMetric(
                category=category,
                name=metric_name,
                value=value,
                percentile=percentile,
                trend=TrendDirection.INSUFFICIENT_DATA,  # Will be updated with historical data
                confidence=0.8,  # Default confidence
                benchmark_comparison=self._get_benchmark_comparison(category, metric_name, value)
            )
            
            skill_metrics.append(skill_metric)
        
        return skill_metrics
    
    def _calculate_percentile(self, category: MetricCategory, metric_name: str, value: float) -> float:
        """Calculate percentile score for a metric against benchmarks"""
        # Find the appropriate benchmark range
        percentile = 0.0
        
        for skill_level in [SkillLevel.BEGINNER, SkillLevel.INTERMEDIATE, SkillLevel.ADVANCED, SkillLevel.EXPERT]:
            benchmark_data = self.benchmarks.get(skill_level, {}).get(category, {})
            benchmark_value = benchmark_data.get(metric_name)
            
            if benchmark_value is None:
                continue
            
            # Handle different metric types
            if metric_name == 'average_reaction_time':
                # Lower is better for reaction time
                if value <= benchmark_value:
                    percentile = max(percentile, self._skill_level_to_percentile(skill_level))
            else:
                # Higher is better for most metrics
                if value >= benchmark_value:
                    percentile = max(percentile, self._skill_level_to_percentile(skill_level))
        
        return min(percentile, 1.0)
    
    def _skill_level_to_percentile(self, skill_level: SkillLevel) -> float:
        """Convert skill level to percentile score"""
        level_percentiles = {
            SkillLevel.BEGINNER: 0.25,
            SkillLevel.INTERMEDIATE: 0.50,
            SkillLevel.ADVANCED: 0.75,
            SkillLevel.EXPERT: 0.95
        }
        return level_percentiles.get(skill_level, 0.0)
    
    def _percentile_to_skill_level(self, percentile: float) -> SkillLevel:
        """Convert percentile score to skill level"""
        if percentile >= 0.85:
            return SkillLevel.EXPERT
        elif percentile >= 0.65:
            return SkillLevel.ADVANCED
        elif percentile >= 0.40:
            return SkillLevel.INTERMEDIATE
        else:
            return SkillLevel.BEGINNER
    
    def _get_benchmark_comparison(self, category: MetricCategory, metric_name: str, value: float) -> Dict[SkillLevel, float]:
        """Get comparison scores against all skill level benchmarks"""
        comparison = {}
        
        for skill_level in SkillLevel:
            benchmark_data = self.benchmarks.get(skill_level, {}).get(category, {})
            benchmark_value = benchmark_data.get(metric_name)
            
            if benchmark_value is None:
                comparison[skill_level] = 0.0
                continue
            
            # Calculate comparison score
            if metric_name == 'average_reaction_time':
                # Lower is better for reaction time
                if benchmark_value > 0:
                    score = min(benchmark_value / max(value, 1), 2.0) / 2.0  # Cap at 2x better
                else:
                    score = 0.0
            else:
                # Higher is better for most metrics
                if benchmark_value > 0:
                    score = min(value / benchmark_value, 2.0) / 2.0  # Cap at 2x better
                else:
                    score = 0.0
            
            comparison[skill_level] = score
        
        return comparison
    
    def _calculate_overall_skill_level(self, category_levels: Dict[MetricCategory, SkillLevel]) -> SkillLevel:
        """Calculate overall skill level from category levels"""
        if not category_levels:
            return SkillLevel.BEGINNER
        
        # Convert skill levels to numeric values for averaging
        level_values = {
            SkillLevel.BEGINNER: 1,
            SkillLevel.INTERMEDIATE: 2,
            SkillLevel.ADVANCED: 3,
            SkillLevel.EXPERT: 4
        }
        
        total_value = sum(level_values[level] for level in category_levels.values())
        avg_value = total_value / len(category_levels)
        
        # Convert back to skill level
        if avg_value >= 3.5:
            return SkillLevel.EXPERT
        elif avg_value >= 2.5:
            return SkillLevel.ADVANCED
        elif avg_value >= 1.5:
            return SkillLevel.INTERMEDIATE
        else:
            return SkillLevel.BEGINNER
    
    def _identify_strengths_weaknesses(
        self, 
        category_levels: Dict[MetricCategory, SkillLevel], 
        skill_metrics: List[SkillMetric]
    ) -> tuple[List[MetricCategory], List[MetricCategory]]:
        """Identify top strengths and weaknesses"""
        if not category_levels:
            return [], []
        
        # Calculate average percentile for each category
        category_scores = {}
        for category in MetricCategory:
            category_metrics = [m for m in skill_metrics if m.category == category]
            if category_metrics:
                avg_percentile = sum(m.percentile for m in category_metrics) / len(category_metrics)
                category_scores[category] = avg_percentile
        
        if not category_scores:
            return [], []
        
        # Sort categories by performance
        sorted_categories = sorted(category_scores.items(), key=lambda x: x[1], reverse=True)
        
        # Top performers are strengths, bottom performers are weaknesses
        num_categories = len(sorted_categories)
        strength_count = max(1, num_categories // 3)  # Top third
        weakness_count = max(1, num_categories // 3)  # Bottom third
        
        strengths = [cat for cat, _ in sorted_categories[:strength_count]]
        weaknesses = [cat for cat, _ in sorted_categories[-weakness_count:]]
        
        return strengths, weaknesses
    
    def _calculate_skill_balance(self, category_levels: Dict[MetricCategory, SkillLevel]) -> float:
        """Calculate how balanced skills are across categories"""
        if len(category_levels) < 2:
            return 1.0  # Perfect balance if only one category
        
        # Convert to numeric values
        level_values = {
            SkillLevel.BEGINNER: 1,
            SkillLevel.INTERMEDIATE: 2,
            SkillLevel.ADVANCED: 3,
            SkillLevel.EXPERT: 4
        }
        
        values = [level_values[level] for level in category_levels.values()]
        
        # Calculate coefficient of variation
        mean_value = sum(values) / len(values)
        if mean_value == 0:
            return 0.0
        
        variance = sum((v - mean_value) ** 2 for v in values) / len(values)
        std_dev = variance ** 0.5
        cv = std_dev / mean_value
        
        # Convert to balance score (lower CV = higher balance)
        balance_score = max(0, 1 - cv)
        return balance_score
    
    def _calculate_improvement_potential(self, skill_metrics: List[SkillMetric]) -> Dict[MetricCategory, float]:
        """Calculate improvement potential for each category"""
        improvement_potential = {}
        
        for category in MetricCategory:
            category_metrics = [m for m in skill_metrics if m.category == category]
            if not category_metrics:
                improvement_potential[category] = 0.0
                continue
            
            # Calculate potential based on current percentile and confidence
            avg_percentile = sum(m.percentile for m in category_metrics) / len(category_metrics)
            avg_confidence = sum(m.confidence for m in category_metrics) / len(category_metrics)
            
            # Higher potential for lower current performance and higher confidence
            potential = (1 - avg_percentile) * avg_confidence
            improvement_potential[category] = potential
        
        return improvement_potential
    
    def get_benchmarks(self) -> Dict[SkillLevel, Dict[MetricCategory, Dict[str, float]]]:
        """Get the benchmark data used for assessment"""
        return self.benchmarks
    
    def get_skill_level_requirements(self, target_level: SkillLevel) -> Dict[MetricCategory, Dict[str, float]]:
        """Get the requirements for a specific skill level"""
        return self.benchmarks.get(target_level, {})
    
    def calculate_progress_to_next_level(self, current_assessment: SkillAssessment) -> Dict[MetricCategory, Dict[str, Any]]:
        """Calculate progress needed to reach next skill level"""
        current_level = current_assessment.overall_skill_level
        
        # Determine next level
        skill_levels = [SkillLevel.BEGINNER, SkillLevel.INTERMEDIATE, SkillLevel.ADVANCED, SkillLevel.EXPERT]
        try:
            current_index = skill_levels.index(current_level)
            if current_index < len(skill_levels) - 1:
                next_level = skill_levels[current_index + 1]
            else:
                next_level = current_level  # Already at max level
        except ValueError:
            next_level = SkillLevel.INTERMEDIATE
        
        progress_info = {}
        
        for category in MetricCategory:
            category_metrics = current_assessment.get_metric_by_category(category)
            if not category_metrics:
                continue
            
            next_level_requirements = self.benchmarks.get(next_level, {}).get(category, {})
            if not next_level_requirements:
                continue
            
            category_progress = {
                'current_level': current_assessment.category_levels.get(category, SkillLevel.BEGINNER),
                'target_level': next_level,
                'metrics_progress': {}
            }
            
            for metric in category_metrics:
                requirement = next_level_requirements.get(metric.name)
                if requirement is not None:
                    if metric.name == 'average_reaction_time':
                        # Lower is better for reaction time
                        progress = max(0, min(1, (metric.value - requirement) / max(metric.value, 1)))
                        gap = max(0, metric.value - requirement)
                    else:
                        # Higher is better for most metrics
                        progress = min(metric.value / max(requirement, 0.001), 1.0)
                        gap = max(0, requirement - metric.value)
                    
                    category_progress['metrics_progress'][metric.name] = {
                        'current_value': metric.value,
                        'required_value': requirement,
                        'progress_percentage': progress,
                        'gap': gap
                    }
            
            progress_info[category] = category_progress
        
        return progress_info
