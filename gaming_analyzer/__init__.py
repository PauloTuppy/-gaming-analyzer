"""
Gaming Performance Analysis System
==================================

A comprehensive educational tool for post-game analysis and skill development
in competitive gaming.

This package provides:
- Post-game performance analysis
- Skill assessment and benchmarking  
- Personalized improvement recommendations
- Progress tracking and visualization
- Educational insights and training plans

Example usage:
    >>> from gaming_analyzer import PostGameAnalyzer, AnalysisVisualizer
    >>> analyzer = PostGameAnalyzer()
    >>> analysis = analyzer.analyze_gameplay(replay_data)
    >>> visualizer = AnalysisVisualizer()
    >>> dashboard = visualizer.generate_performance_dashboard(analysis)
"""

__version__ = "1.0.0"
__author__ = "Gaming Analytics Team"
__email__ = "team@gaminganalytics.com"

# Core analysis components
from .core.analyzer import PostGameAnalyzer
from .core.metrics import PerformanceMetrics
from .core.skill_assessment import SkillAssessor
from .core.recommendations import RecommendationEngine

# Configuration
from .config.settings import AnalysisConfig

# Visualization components (placeholder)
# from .visualization.dashboard import AnalysisVisualizer
# from .visualization.charts import ChartGenerator

# Data processing components (placeholder)
# from .data.parser import ReplayDataParser
# from .data.preprocessor import DataPreprocessor

# Utilities (placeholder)
# from .utils.helpers import load_replay_data, export_analysis

# Type definitions
from .types.analysis_types import (
    AnalysisResult,
    SkillMetric,
    ImprovementRecommendation,
    PerformanceReport
)

__all__ = [
    # Core classes
    "PostGameAnalyzer",
    "PerformanceMetrics",
    "SkillAssessor",
    "RecommendationEngine",

    # Configuration
    "AnalysisConfig",

    # Types
    "AnalysisResult",
    "SkillMetric",
    "ImprovementRecommendation",
    "PerformanceReport",
]

# Package metadata
__package_info__ = {
    "name": "gaming-analyzer",
    "version": __version__,
    "description": "Educational post-game analysis system for competitive gaming",
    "author": __author__,
    "author_email": __email__,
    "url": "https://github.com/gaming-analytics/gaming-analyzer",
    "license": "MIT",
    "keywords": ["gaming", "analysis", "education", "performance", "esports"],
    "classifiers": [
        "Development Status :: 4 - Beta",
        "Intended Audience :: Education", 
        "Topic :: Games/Entertainment",
        "Topic :: Education",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9", 
        "Programming Language :: Python :: 3.10",
    ],
}

# Configuration defaults
DEFAULT_CONFIG = {
    "analysis": {
        "skill_categories": [
            "aim_accuracy",
            "positioning", 
            "decision_making",
            "resource_management",
            "mechanical_skill"
        ],
        "benchmark_levels": ["beginner", "intermediate", "advanced", "expert"],
        "min_sessions_for_trends": 5,
        "confidence_threshold": 0.8
    },
    "visualization": {
        "theme": "modern",
        "color_scheme": "professional", 
        "export_format": "html",
        "chart_types": ["radar", "bar", "line", "heatmap"]
    },
    "recommendations": {
        "max_recommendations": 5,
        "focus_on_weaknesses": True,
        "include_time_estimates": True,
        "personalization_level": "high"
    }
}

def get_version():
    """Get the current version of the package."""
    return __version__

def get_package_info():
    """Get comprehensive package information."""
    return __package_info__.copy()

def get_default_config():
    """Get the default configuration dictionary."""
    return DEFAULT_CONFIG.copy()

# Initialize logging
import logging

logging.getLogger(__name__).addHandler(logging.NullHandler())

# Package-level logger
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

def setup_logging(level=logging.INFO, format_string=None):
    """
    Set up package logging configuration.
    
    Args:
        level: Logging level (default: INFO)
        format_string: Custom format string for log messages
    """
    if format_string is None:
        format_string = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    
    logging.basicConfig(level=level, format=format_string)
    logger.info(f"Gaming Analyzer v{__version__} initialized")

# Validation functions
def validate_replay_data(replay_data):
    """
    Validate replay data structure.
    
    Args:
        replay_data: Dictionary containing replay data
        
    Returns:
        bool: True if valid, False otherwise
        
    Raises:
        ValueError: If replay data is invalid
    """
    required_fields = ['metadata', 'shots', 'positions']
    
    if not isinstance(replay_data, dict):
        raise ValueError("Replay data must be a dictionary")
    
    missing_fields = [field for field in required_fields if field not in replay_data]
    if missing_fields:
        raise ValueError(f"Missing required fields: {missing_fields}")
    
    return True

def validate_analysis_config(config):
    """
    Validate analysis configuration.
    
    Args:
        config: Configuration dictionary
        
    Returns:
        bool: True if valid, False otherwise
        
    Raises:
        ValueError: If configuration is invalid
    """
    if not isinstance(config, dict):
        raise ValueError("Configuration must be a dictionary")
    
    if 'analysis' not in config:
        raise ValueError("Configuration must contain 'analysis' section")
    
    return True

# Quick start function
def quick_analysis(replay_data, config=None):
    """
    Perform a quick analysis with default settings.
    
    Args:
        replay_data: Replay data dictionary
        config: Optional configuration (uses defaults if None)
        
    Returns:
        AnalysisResult: Complete analysis result
    """
    if config is None:
        config = get_default_config()
    
    validate_replay_data(replay_data)
    validate_analysis_config(config)
    
    analyzer = PostGameAnalyzer(config=config)
    return analyzer.analyze_gameplay(replay_data)

# Export convenience function
def generate_report(analysis_result, output_path="analysis_report.html"):
    """
    Generate and save an HTML report from analysis results.
    
    Args:
        analysis_result: Result from PostGameAnalyzer.analyze_gameplay()
        output_path: Path to save the HTML report
        
    Returns:
        str: Path to the generated report
    """
    visualizer = AnalysisVisualizer()
    dashboard = visualizer.generate_performance_dashboard(analysis_result)
    html_content = visualizer.export_dashboard_html(dashboard)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    logger.info(f"Report generated: {output_path}")
    return output_path
