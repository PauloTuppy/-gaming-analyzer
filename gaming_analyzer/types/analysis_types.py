"""
Type definitions for the Gaming Analysis System
==============================================

This module defines all the data types and structures used throughout
the analysis system for type safety and clear interfaces.
"""

from typing import Dict, List, Optional, Union, Any
from dataclasses import dataclass, field
from enum import Enum
from datetime import datetime

class SkillLevel(Enum):
    """Enumeration of skill levels"""
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate" 
    ADVANCED = "advanced"
    EXPERT = "expert"

class MetricCategory(Enum):
    """Enumeration of performance metric categories"""
    AIM_ACCURACY = "aim_accuracy"
    POSITIONING = "positioning"
    DECISION_MAKING = "decision_making"
    RESOURCE_MANAGEMENT = "resource_management"
    MECHANICAL_SKILL = "mechanical_skill"
    GAME_SENSE = "game_sense"

class TrendDirection(Enum):
    """Enumeration of trend directions"""
    IMPROVING = "improving"
    STABLE = "stable"
    DECLINING = "declining"
    INSUFFICIENT_DATA = "insufficient_data"

class RecommendationPriority(Enum):
    """Enumeration of recommendation priorities"""
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"

@dataclass
class SkillMetric:
    """Represents a single skill metric measurement"""
    category: MetricCategory
    name: str
    value: float
    percentile: float
    trend: TrendDirection
    confidence: float
    benchmark_comparison: Dict[SkillLevel, float] = field(default_factory=dict)
    
    def __post_init__(self):
        """Validate metric values after initialization"""
        if not 0 <= self.value <= 1 and self.category != MetricCategory.MECHANICAL_SKILL:
            # Mechanical skills might have different scales (e.g., reaction time in ms)
            pass
        if not 0 <= self.percentile <= 1:
            raise ValueError("Percentile must be between 0 and 1")
        if not 0 <= self.confidence <= 1:
            raise ValueError("Confidence must be between 0 and 1")

@dataclass
class PerformanceReport:
    """Complete performance report for a single match"""
    match_id: str
    timestamp: datetime
    duration_seconds: int
    game_mode: str
    map_name: str
    
    # Core metrics by category
    aim_metrics: Dict[str, float] = field(default_factory=dict)
    positioning_metrics: Dict[str, float] = field(default_factory=dict)
    decision_metrics: Dict[str, float] = field(default_factory=dict)
    resource_metrics: Dict[str, float] = field(default_factory=dict)
    mechanical_metrics: Dict[str, float] = field(default_factory=dict)
    
    # Overall scores
    overall_score: float = 0.0
    skill_balance_score: float = 0.0
    
    # Raw data references
    raw_data_path: Optional[str] = None
    
    def get_category_metrics(self, category: MetricCategory) -> Dict[str, float]:
        """Get metrics for a specific category"""
        category_map = {
            MetricCategory.AIM_ACCURACY: self.aim_metrics,
            MetricCategory.POSITIONING: self.positioning_metrics,
            MetricCategory.DECISION_MAKING: self.decision_metrics,
            MetricCategory.RESOURCE_MANAGEMENT: self.resource_metrics,
            MetricCategory.MECHANICAL_SKILL: self.mechanical_metrics
        }
        return category_map.get(category, {})

@dataclass
class ImprovementRecommendation:
    """Represents a specific improvement recommendation"""
    id: str
    priority: RecommendationPriority
    category: MetricCategory
    title: str
    description: str
    specific_actions: List[str]
    expected_improvement: float
    time_investment_minutes: int
    difficulty_level: str
    prerequisites: List[str] = field(default_factory=list)
    related_metrics: List[str] = field(default_factory=list)
    
    # Progress tracking
    completion_status: float = 0.0  # 0.0 to 1.0
    last_practiced: Optional[datetime] = None
    effectiveness_score: Optional[float] = None
    
    def mark_practiced(self, effectiveness: Optional[float] = None):
        """Mark this recommendation as practiced"""
        self.last_practiced = datetime.now()
        if effectiveness is not None:
            self.effectiveness_score = effectiveness

@dataclass
class SkillAssessment:
    """Complete skill assessment for a player"""
    overall_skill_level: SkillLevel
    category_levels: Dict[MetricCategory, SkillLevel] = field(default_factory=dict)
    skill_metrics: List[SkillMetric] = field(default_factory=list)
    strengths: List[MetricCategory] = field(default_factory=list)
    weaknesses: List[MetricCategory] = field(default_factory=list)
    skill_balance_score: float = 0.0
    improvement_potential: Dict[MetricCategory, float] = field(default_factory=dict)
    
    def get_metric_by_category(self, category: MetricCategory) -> List[SkillMetric]:
        """Get all metrics for a specific category"""
        return [metric for metric in self.skill_metrics if metric.category == category]
    
    def get_overall_percentile(self) -> float:
        """Calculate overall percentile across all categories"""
        if not self.skill_metrics:
            return 0.0
        return sum(metric.percentile for metric in self.skill_metrics) / len(self.skill_metrics)

@dataclass
class ProgressTrend:
    """Represents progress trend for a specific metric or category"""
    category: MetricCategory
    metric_name: str
    trend_direction: TrendDirection
    improvement_rate: float  # Rate of change per session
    recent_scores: List[float] = field(default_factory=list)
    confidence_level: float = 0.0
    sessions_analyzed: int = 0
    
    def add_score(self, score: float):
        """Add a new score to the trend analysis"""
        self.recent_scores.append(score)
        if len(self.recent_scores) > 10:  # Keep only last 10 scores
            self.recent_scores.pop(0)
        self.sessions_analyzed += 1

@dataclass
class TrainingPlan:
    """Represents a personalized training plan"""
    player_id: str
    created_date: datetime
    target_skill_level: SkillLevel
    focus_categories: List[MetricCategory]
    recommendations: List[ImprovementRecommendation]
    estimated_timeline_weeks: int
    daily_time_budget_minutes: int
    
    # Progress tracking
    completion_percentage: float = 0.0
    last_updated: datetime = field(default_factory=datetime.now)
    effectiveness_score: Optional[float] = None
    
    def get_recommendations_by_category(self, category: MetricCategory) -> List[ImprovementRecommendation]:
        """Get recommendations for a specific category"""
        return [rec for rec in self.recommendations if rec.category == category]
    
    def update_progress(self):
        """Update overall progress based on recommendation completion"""
        if not self.recommendations:
            self.completion_percentage = 0.0
            return
        
        total_completion = sum(rec.completion_status for rec in self.recommendations)
        self.completion_percentage = total_completion / len(self.recommendations)
        self.last_updated = datetime.now()

@dataclass
class AnalysisResult:
    """Complete analysis result containing all components"""
    analysis_id: str
    timestamp: datetime
    player_id: str
    
    # Core analysis components
    performance_report: PerformanceReport
    skill_assessment: SkillAssessment
    improvement_recommendations: List[ImprovementRecommendation]
    progress_trends: List[ProgressTrend] = field(default_factory=list)
    
    # Benchmarking and comparison
    skill_benchmarks: Dict[SkillLevel, Dict[MetricCategory, float]] = field(default_factory=dict)
    peer_comparison: Optional[Dict[str, float]] = None
    
    # Training and development
    training_plan: Optional[TrainingPlan] = None
    
    # Metadata
    analysis_version: str = "1.0.0"
    config_used: Dict[str, Any] = field(default_factory=dict)
    
    def get_top_recommendations(self, n: int = 3) -> List[ImprovementRecommendation]:
        """Get top N recommendations by priority"""
        sorted_recs = sorted(
            self.improvement_recommendations,
            key=lambda x: (x.priority.value, -x.expected_improvement)
        )
        return sorted_recs[:n]
    
    def get_category_summary(self, category: MetricCategory) -> Dict[str, Any]:
        """Get summary information for a specific category"""
        category_metrics = self.skill_assessment.get_metric_by_category(category)
        category_recs = [rec for rec in self.improvement_recommendations if rec.category == category]
        category_trends = [trend for trend in self.progress_trends if trend.category == category]
        
        return {
            'metrics': category_metrics,
            'recommendations': category_recs,
            'trends': category_trends,
            'skill_level': self.skill_assessment.category_levels.get(category),
            'improvement_potential': self.skill_assessment.improvement_potential.get(category, 0.0)
        }

# Type aliases for common data structures
ReplayData = Dict[str, Any]
MetricValue = Union[int, float]
ConfigDict = Dict[str, Any]
BenchmarkData = Dict[SkillLevel, Dict[MetricCategory, float]]

# Validation functions
def validate_skill_metric(metric: SkillMetric) -> bool:
    """Validate a skill metric object"""
    try:
        # Check value ranges
        if metric.category != MetricCategory.MECHANICAL_SKILL:
            if not 0 <= metric.value <= 1:
                return False
        
        if not 0 <= metric.percentile <= 1:
            return False
            
        if not 0 <= metric.confidence <= 1:
            return False
            
        return True
    except Exception:
        return False

def validate_analysis_result(result: AnalysisResult) -> bool:
    """Validate a complete analysis result"""
    try:
        # Check required fields
        if not result.analysis_id or not result.player_id:
            return False
        
        # Validate skill metrics
        for metric in result.skill_assessment.skill_metrics:
            if not validate_skill_metric(metric):
                return False
        
        # Check recommendations have valid priorities
        for rec in result.improvement_recommendations:
            if rec.priority not in RecommendationPriority:
                return False
        
        return True
    except Exception:
        return False

# Factory functions for creating common objects
def create_skill_metric(
    category: MetricCategory,
    name: str,
    value: float,
    percentile: float = 0.0,
    trend: TrendDirection = TrendDirection.INSUFFICIENT_DATA,
    confidence: float = 1.0
) -> SkillMetric:
    """Factory function to create a SkillMetric with validation"""
    metric = SkillMetric(
        category=category,
        name=name,
        value=value,
        percentile=percentile,
        trend=trend,
        confidence=confidence
    )
    
    if not validate_skill_metric(metric):
        raise ValueError(f"Invalid skill metric: {metric}")
    
    return metric

def create_improvement_recommendation(
    category: MetricCategory,
    title: str,
    description: str,
    actions: List[str],
    expected_improvement: float = 0.1,
    time_investment: int = 30,
    priority: RecommendationPriority = RecommendationPriority.MEDIUM
) -> ImprovementRecommendation:
    """Factory function to create an ImprovementRecommendation"""
    import uuid
    
    return ImprovementRecommendation(
        id=str(uuid.uuid4()),
        priority=priority,
        category=category,
        title=title,
        description=description,
        specific_actions=actions,
        expected_improvement=expected_improvement,
        time_investment_minutes=time_investment,
        difficulty_level="medium"
    )
