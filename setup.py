"""
Setup script for Gaming Performance Analysis System
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="gaming-analyzer",
    version="1.0.0",
    author="Gaming Analytics Team",
    author_email="team@gaminganalytics.com",
    description="Educational post-game analysis system for competitive gaming",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/gaming-analytics/gaming-analyzer",
    packages=find_packages(),
    classifiers=[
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
    python_requires=">=3.8",
    install_requires=requirements,
    extras_require={
        "dev": [
            "pytest>=6.2.0",
            "pytest-cov>=2.12.0",
            "black>=21.0.0",
            "flake8>=3.9.0",
            "mypy>=0.910",
        ],
        "ml": [
            "scikit-learn>=1.0.0",
            "tensorflow>=2.6.0",
        ],
        "web": [
            "flask>=2.0.0",
            "dash>=2.0.0",
        ]
    },
    entry_points={
        "console_scripts": [
            "gaming-analyzer=gaming_analyzer.cli:main",
        ],
    },
    include_package_data=True,
    package_data={
        "gaming_analyzer": [
            "templates/*.html",
            "static/*.css",
            "static/*.js",
            "config/*.yaml",
        ],
    },
)
