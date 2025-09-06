"""
Configuration Management
========================

This package handles configuration management for the Gaming Performance
Analysis System.
"""

from .settings import (
    AnalysisConfig, ConfigManager, 
    get_config, reload_config, create_default_config,
    get_benchmarks, get_benchmark_for_level, get_benchmark_for_category,
    DEFAULT_BENCHMARKS
)

__all__ = [
    'AnalysisConfig', 'ConfigManager',
    'get_config', 'reload_config', 'create_default_config',
    'get_benchmarks', 'get_benchmark_for_level', 'get_benchmark_for_category',
    'DEFAULT_BENCHMARKS'
]
