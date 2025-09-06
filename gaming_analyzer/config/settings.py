"""
Configuration Management for Gaming Analysis System
==================================================

This module handles all configuration settings, defaults, and validation
for the analysis system.
"""

import os
import yaml
from typing import Dict, Any, Optional, List
from pathlib import Path
from dataclasses import dataclass, field

from ..types.analysis_types import SkillLevel, MetricCategory

@dataclass
class AnalysisConfig:
    """Main configuration class for the analysis system"""
    
    # Analysis settings
    skill_categories: List[str] = field(default_factory=lambda: [
        "aim_accuracy", "positioning", "decision_making", 
        "resource_management", "mechanical_skill"
    ])
    benchmark_levels: List[str] = field(default_factory=lambda: [
        "beginner", "intermediate", "advanced", "expert"
    ])
    min_sessions_for_trends: int = 5
    confidence_threshold: float = 0.8
    
    # Visualization settings
    theme: str = "modern"
    color_scheme: str = "professional"
    export_format: str = "html"
    chart_types: List[str] = field(default_factory=lambda: [
        "radar", "bar", "line", "heatmap"
    ])
    
    # Recommendation settings
    max_recommendations: int = 5
    focus_on_weaknesses: bool = True
    include_time_estimates: bool = True
    personalization_level: str = "high"
    
    # Data processing settings
    data_validation_strict: bool = True
    cache_analysis_results: bool = True
    cache_duration_hours: int = 24
    
    # Logging settings
    log_level: str = "INFO"
    log_to_file: bool = False
    log_file_path: str = "gaming_analyzer.log"
    
    @classmethod
    def from_dict(cls, config_dict: Dict[str, Any]) -> 'AnalysisConfig':
        """Create config from dictionary"""
        # Flatten nested config structure
        flattened = {}
        
        for section, values in config_dict.items():
            if isinstance(values, dict):
                for key, value in values.items():
                    flattened[key] = value
            else:
                flattened[section] = values
        
        # Create config with only valid fields
        valid_fields = {f.name for f in cls.__dataclass_fields__.values()}
        filtered_config = {k: v for k, v in flattened.items() if k in valid_fields}
        
        return cls(**filtered_config)
    
    @classmethod
    def from_yaml(cls, yaml_path: str) -> 'AnalysisConfig':
        """Load configuration from YAML file"""
        with open(yaml_path, 'r') as f:
            config_dict = yaml.safe_load(f)
        return cls.from_dict(config_dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert config to dictionary"""
        return {
            'analysis': {
                'skill_categories': self.skill_categories,
                'benchmark_levels': self.benchmark_levels,
                'min_sessions_for_trends': self.min_sessions_for_trends,
                'confidence_threshold': self.confidence_threshold,
                'data_validation_strict': self.data_validation_strict,
                'cache_analysis_results': self.cache_analysis_results,
                'cache_duration_hours': self.cache_duration_hours
            },
            'visualization': {
                'theme': self.theme,
                'color_scheme': self.color_scheme,
                'export_format': self.export_format,
                'chart_types': self.chart_types
            },
            'recommendations': {
                'max_recommendations': self.max_recommendations,
                'focus_on_weaknesses': self.focus_on_weaknesses,
                'include_time_estimates': self.include_time_estimates,
                'personalization_level': self.personalization_level
            },
            'logging': {
                'log_level': self.log_level,
                'log_to_file': self.log_to_file,
                'log_file_path': self.log_file_path
            }
        }
    
    def save_to_yaml(self, yaml_path: str):
        """Save configuration to YAML file"""
        with open(yaml_path, 'w') as f:
            yaml.dump(self.to_dict(), f, default_flow_style=False, indent=2)
    
    def validate(self) -> List[str]:
        """Validate configuration and return list of errors"""
        errors = []
        
        # Validate skill categories
        valid_categories = {cat.value for cat in MetricCategory}
        invalid_categories = set(self.skill_categories) - valid_categories
        if invalid_categories:
            errors.append(f"Invalid skill categories: {invalid_categories}")
        
        # Validate benchmark levels
        valid_levels = {level.value for level in SkillLevel}
        invalid_levels = set(self.benchmark_levels) - valid_levels
        if invalid_levels:
            errors.append(f"Invalid benchmark levels: {invalid_levels}")
        
        # Validate numeric ranges
        if not 0 <= self.confidence_threshold <= 1:
            errors.append("confidence_threshold must be between 0 and 1")
        
        if self.min_sessions_for_trends < 2:
            errors.append("min_sessions_for_trends must be at least 2")
        
        if self.max_recommendations < 1:
            errors.append("max_recommendations must be at least 1")
        
        # Validate string choices
        valid_themes = ["modern", "classic", "dark", "light"]
        if self.theme not in valid_themes:
            errors.append(f"theme must be one of: {valid_themes}")
        
        valid_color_schemes = ["professional", "vibrant", "monochrome", "custom"]
        if self.color_scheme not in valid_color_schemes:
            errors.append(f"color_scheme must be one of: {valid_color_schemes}")
        
        valid_export_formats = ["html", "pdf", "json", "csv"]
        if self.export_format not in valid_export_formats:
            errors.append(f"export_format must be one of: {valid_export_formats}")
        
        valid_personalization = ["low", "medium", "high"]
        if self.personalization_level not in valid_personalization:
            errors.append(f"personalization_level must be one of: {valid_personalization}")
        
        return errors

class ConfigManager:
    """Manages configuration loading, validation, and defaults"""
    
    DEFAULT_CONFIG_PATHS = [
        "config.yaml",
        "gaming_analyzer_config.yaml",
        os.path.expanduser("~/.gaming_analyzer/config.yaml"),
        "/etc/gaming_analyzer/config.yaml"
    ]
    
    def __init__(self, config_path: Optional[str] = None):
        self.config_path = config_path
        self._config: Optional[AnalysisConfig] = None
    
    def load_config(self) -> AnalysisConfig:
        """Load configuration from file or use defaults"""
        if self._config is not None:
            return self._config
        
        # Try to load from specified path first
        if self.config_path and os.path.exists(self.config_path):
            try:
                self._config = AnalysisConfig.from_yaml(self.config_path)
                errors = self._config.validate()
                if errors:
                    raise ValueError(f"Configuration validation errors: {errors}")
                return self._config
            except Exception as e:
                print(f"Warning: Failed to load config from {self.config_path}: {e}")
        
        # Try default paths
        for path in self.DEFAULT_CONFIG_PATHS:
            if os.path.exists(path):
                try:
                    self._config = AnalysisConfig.from_yaml(path)
                    errors = self._config.validate()
                    if errors:
                        print(f"Warning: Configuration validation errors: {errors}")
                        continue
                    return self._config
                except Exception as e:
                    print(f"Warning: Failed to load config from {path}: {e}")
                    continue
        
        # Use default configuration
        self._config = AnalysisConfig()
        return self._config
    
    def get_config(self) -> AnalysisConfig:
        """Get current configuration (loads if not already loaded)"""
        return self.load_config()
    
    def reload_config(self) -> AnalysisConfig:
        """Force reload configuration from file"""
        self._config = None
        return self.load_config()
    
    def create_default_config(self, output_path: str = "config.yaml"):
        """Create a default configuration file"""
        default_config = AnalysisConfig()
        default_config.save_to_yaml(output_path)
        print(f"Default configuration created at: {output_path}")

# Global configuration instance
_config_manager = ConfigManager()

def get_config(config_path: Optional[str] = None) -> AnalysisConfig:
    """Get the global configuration instance"""
    if config_path:
        # Create new manager for specific path
        manager = ConfigManager(config_path)
        return manager.load_config()
    return _config_manager.get_config()

def reload_config() -> AnalysisConfig:
    """Reload the global configuration"""
    return _config_manager.reload_config()

def create_default_config(output_path: str = "config.yaml"):
    """Create a default configuration file"""
    _config_manager.create_default_config(output_path)

# Benchmark data configuration
DEFAULT_BENCHMARKS = {
    SkillLevel.BEGINNER: {
        MetricCategory.AIM_ACCURACY: {
            'overall_accuracy': 0.35,
            'headshot_rate': 0.15,
            'first_shot_accuracy': 0.30,
            'consistency_score': 0.40
        },
        MetricCategory.POSITIONING: {
            'safe_positioning_score': 4.0,
            'map_coverage_score': 0.30,
            'rotation_efficiency': 0.40,
            'predictability_score': 0.30
        },
        MetricCategory.DECISION_MAKING: {
            'engagement_decision_quality': 0.40,
            'utility_decision_quality': 0.35,
            'risk_management_score': 0.30,
            'situational_awareness': 0.35
        },
        MetricCategory.RESOURCE_MANAGEMENT: {
            'economy_efficiency': 0.40,
            'utility_efficiency': 0.35,
            'ammo_efficiency': 0.45
        },
        MetricCategory.MECHANICAL_SKILL: {
            'average_reaction_time': 300,
            'movement_efficiency': 0.40,
            'input_precision': 0.35,
            'mechanical_consistency': 0.40
        }
    },
    SkillLevel.INTERMEDIATE: {
        MetricCategory.AIM_ACCURACY: {
            'overall_accuracy': 0.55,
            'headshot_rate': 0.25,
            'first_shot_accuracy': 0.50,
            'consistency_score': 0.60
        },
        MetricCategory.POSITIONING: {
            'safe_positioning_score': 6.0,
            'map_coverage_score': 0.50,
            'rotation_efficiency': 0.60,
            'predictability_score': 0.50
        },
        MetricCategory.DECISION_MAKING: {
            'engagement_decision_quality': 0.60,
            'utility_decision_quality': 0.55,
            'risk_management_score': 0.50,
            'situational_awareness': 0.55
        },
        MetricCategory.RESOURCE_MANAGEMENT: {
            'economy_efficiency': 0.60,
            'utility_efficiency': 0.55,
            'ammo_efficiency': 0.65
        },
        MetricCategory.MECHANICAL_SKILL: {
            'average_reaction_time': 250,
            'movement_efficiency': 0.60,
            'input_precision': 0.55,
            'mechanical_consistency': 0.60
        }
    },
    SkillLevel.ADVANCED: {
        MetricCategory.AIM_ACCURACY: {
            'overall_accuracy': 0.70,
            'headshot_rate': 0.35,
            'first_shot_accuracy': 0.65,
            'consistency_score': 0.75
        },
        MetricCategory.POSITIONING: {
            'safe_positioning_score': 7.5,
            'map_coverage_score': 0.70,
            'rotation_efficiency': 0.75,
            'predictability_score': 0.70
        },
        MetricCategory.DECISION_MAKING: {
            'engagement_decision_quality': 0.75,
            'utility_decision_quality': 0.70,
            'risk_management_score': 0.70,
            'situational_awareness': 0.75
        },
        MetricCategory.RESOURCE_MANAGEMENT: {
            'economy_efficiency': 0.75,
            'utility_efficiency': 0.70,
            'ammo_efficiency': 0.80
        },
        MetricCategory.MECHANICAL_SKILL: {
            'average_reaction_time': 200,
            'movement_efficiency': 0.75,
            'input_precision': 0.70,
            'mechanical_consistency': 0.80
        }
    },
    SkillLevel.EXPERT: {
        MetricCategory.AIM_ACCURACY: {
            'overall_accuracy': 0.85,
            'headshot_rate': 0.45,
            'first_shot_accuracy': 0.80,
            'consistency_score': 0.90
        },
        MetricCategory.POSITIONING: {
            'safe_positioning_score': 9.0,
            'map_coverage_score': 0.85,
            'rotation_efficiency': 0.90,
            'predictability_score': 0.85
        },
        MetricCategory.DECISION_MAKING: {
            'engagement_decision_quality': 0.90,
            'utility_decision_quality': 0.85,
            'risk_management_score': 0.85,
            'situational_awareness': 0.90
        },
        MetricCategory.RESOURCE_MANAGEMENT: {
            'economy_efficiency': 0.90,
            'utility_efficiency': 0.85,
            'ammo_efficiency': 0.95
        },
        MetricCategory.MECHANICAL_SKILL: {
            'average_reaction_time': 180,
            'movement_efficiency': 0.90,
            'input_precision': 0.85,
            'mechanical_consistency': 0.95
        }
    }
}

def get_benchmarks() -> Dict[SkillLevel, Dict[MetricCategory, Dict[str, float]]]:
    """Get the default benchmark data"""
    return DEFAULT_BENCHMARKS.copy()

def get_benchmark_for_level(level: SkillLevel) -> Dict[MetricCategory, Dict[str, float]]:
    """Get benchmark data for a specific skill level"""
    return DEFAULT_BENCHMARKS.get(level, {})

def get_benchmark_for_category(level: SkillLevel, category: MetricCategory) -> Dict[str, float]:
    """Get benchmark data for a specific skill level and category"""
    return DEFAULT_BENCHMARKS.get(level, {}).get(category, {})
