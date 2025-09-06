"""
Type Definitions
===============

This package contains all type definitions and data structures used
throughout the Gaming Performance Analysis System.
"""

from .analysis_types import (
    SkillLevel, MetricCategory, TrendDirection, RecommendationPriority,
    SkillMetric, PerformanceReport, ImprovementRecommendation,
    SkillAssessment, ProgressTrend, TrainingPlan, AnalysisResult,
    ReplayData, MetricValue, ConfigDict, BenchmarkData,
    validate_skill_metric, validate_analysis_result,
    create_skill_metric, create_improvement_recommendation
)

__all__ = [
    # Enums
    'SkillLevel', 'MetricCategory', 'TrendDirection', 'RecommendationPriority',
    
    # Data classes
    'SkillMetric', 'PerformanceReport', 'ImprovementRecommendation',
    'SkillAssessment', 'ProgressTrend', 'TrainingPlan', 'AnalysisResult',
    
    # Type aliases
    'ReplayData', 'MetricValue', 'ConfigDict', 'BenchmarkData',
    
    # Validation functions
    'validate_skill_metric', 'validate_analysis_result',
    
    # Factory functions
    'create_skill_metric', 'create_improvement_recommendation'
]
