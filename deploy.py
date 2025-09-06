#!/usr/bin/env python3
"""
Gaming Performance Analysis System - Deployment Script
======================================================

Automated deployment script that sets up the environment, installs dependencies,
runs tests, and prepares the system for production use.
"""

import os
import sys
import subprocess
import json
from pathlib import Path
from datetime import datetime

class DeploymentManager:
    """Manages the deployment process"""
    
    def __init__(self):
        self.project_root = Path(__file__).parent
        self.deployment_log = []
        
    def log(self, message, level="INFO"):
        """Log deployment messages"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        log_entry = f"[{timestamp}] {level}: {message}"
        print(log_entry)
        self.deployment_log.append(log_entry)
    
    def run_command(self, command, description=""):
        """Run a command and handle errors"""
        if description:
            self.log(f"Running: {description}")
        
        try:
            result = subprocess.run(
                command, 
                shell=True, 
                capture_output=True, 
                text=True,
                cwd=self.project_root
            )
            
            if result.returncode == 0:
                self.log(f"✅ Success: {description or command}")
                return True, result.stdout
            else:
                self.log(f"❌ Failed: {description or command}", "ERROR")
                self.log(f"Error output: {result.stderr}", "ERROR")
                return False, result.stderr
                
        except Exception as e:
            self.log(f"❌ Exception running command: {e}", "ERROR")
            return False, str(e)
    
    def check_python_version(self):
        """Check Python version compatibility"""
        self.log("🐍 Checking Python version...")
        
        version = sys.version_info
        if version.major == 3 and version.minor >= 8:
            self.log(f"✅ Python {version.major}.{version.minor}.{version.micro} is compatible")
            return True
        else:
            self.log(f"❌ Python {version.major}.{version.minor}.{version.micro} is not supported. Need Python 3.8+", "ERROR")
            return False
    
    def setup_virtual_environment(self):
        """Set up virtual environment"""
        self.log("🔧 Setting up virtual environment...")
        
        venv_path = self.project_root / "venv"
        
        if venv_path.exists():
            self.log("Virtual environment already exists")
            return True
        
        # Create virtual environment
        success, output = self.run_command(
            f"python -m venv venv",
            "Creating virtual environment"
        )
        
        if not success:
            return False
        
        # Activate and upgrade pip
        if os.name == 'nt':  # Windows
            pip_cmd = "venv\\Scripts\\pip"
            python_cmd = "venv\\Scripts\\python"
        else:  # Unix/Linux/Mac
            pip_cmd = "venv/bin/pip"
            python_cmd = "venv/bin/python"
        
        success, output = self.run_command(
            f"{pip_cmd} install --upgrade pip",
            "Upgrading pip"
        )
        
        return success
    
    def install_dependencies(self):
        """Install required dependencies"""
        self.log("📦 Installing dependencies...")
        
        if os.name == 'nt':  # Windows
            pip_cmd = "venv\\Scripts\\pip"
        else:  # Unix/Linux/Mac
            pip_cmd = "venv/bin/pip"
        
        # Install from requirements.txt
        success, output = self.run_command(
            f"{pip_cmd} install -r requirements.txt",
            "Installing requirements"
        )
        
        if not success:
            return False
        
        # Install package in development mode
        success, output = self.run_command(
            f"{pip_cmd} install -e .",
            "Installing package in development mode"
        )
        
        return success
    
    def run_system_tests(self):
        """Run system validation tests"""
        self.log("🧪 Running system tests...")
        
        if os.name == 'nt':  # Windows
            python_cmd = "venv\\Scripts\\python"
        else:  # Unix/Linux/Mac
            python_cmd = "venv/bin/python"
        
        # Run validation script
        success, output = self.run_command(
            f"{python_cmd} validate_system.py",
            "Running system validation"
        )
        
        if not success:
            return False
        
        # Run test suite if it exists
        if (self.project_root / "test_system.py").exists():
            success, output = self.run_command(
                f"{python_cmd} test_system.py",
                "Running test suite"
            )
        
        return success
    
    def create_deployment_package(self):
        """Create deployment package"""
        self.log("📦 Creating deployment package...")
        
        # Create dist directory
        dist_dir = self.project_root / "dist"
        dist_dir.mkdir(exist_ok=True)
        
        # Create deployment info
        deployment_info = {
            "name": "Gaming Performance Analysis System",
            "version": "1.0.0",
            "deployment_date": datetime.now().isoformat(),
            "python_version": f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}",
            "components": [
                "Core Analysis Engine",
                "Skill Assessment System", 
                "Recommendation Engine",
                "Configuration Management",
                "Type System"
            ],
            "status": "Ready for Production"
        }
        
        with open(dist_dir / "deployment_info.json", "w") as f:
            json.dump(deployment_info, f, indent=2)
        
        self.log("✅ Deployment package created in dist/")
        return True
    
    def generate_usage_examples(self):
        """Generate usage examples"""
        self.log("📚 Generating usage examples...")
        
        examples_dir = self.project_root / "examples"
        examples_dir.mkdir(exist_ok=True)
        
        # Create basic usage example
        basic_example = '''#!/usr/bin/env python3
"""
Basic Usage Example - Gaming Performance Analysis System
========================================================
"""

from gaming_analyzer import PostGameAnalyzer, AnalysisConfig

def main():
    # Initialize analyzer
    config = AnalysisConfig()
    analyzer = PostGameAnalyzer(config)
    
    # Sample replay data (replace with real data)
    replay_data = {
        'metadata': {
            'match_id': 'example_001',
            'duration': 1800,
            'game_mode': 'classic',
            'map': 'bermuda'
        },
        'shots': [
            {'hit': True, 'headshot': False, 'timestamp': 120},
            {'hit': False, 'headshot': False, 'timestamp': 125},
            {'hit': True, 'headshot': True, 'timestamp': 180}
        ],
        'positions': [
            {'x': 100, 'y': 200, 'timestamp': 0, 'safe': True},
            {'x': 150, 'y': 220, 'timestamp': 30, 'safe': True}
        ],
        'engagements': [
            {'won': True, 'timestamp': 200, 'good_decision': True}
        ],
        'utility_usage': [],
        'economy': {},
        'ammo_usage': [],
        'inputs': [],
        'movement': []
    }
    
    # Analyze gameplay
    result = analyzer.analyze_gameplay(replay_data, "example_player")
    
    # Display results
    print(f"Overall Score: {result.performance_report.overall_score:.1%}")
    print(f"Skill Level: {result.skill_assessment.overall_skill_level.value}")
    print(f"Top Recommendations: {len(result.improvement_recommendations)}")
    
    for i, rec in enumerate(result.improvement_recommendations[:3], 1):
        print(f"  {i}. {rec.title} (Expected: {rec.expected_improvement:.1%})")

if __name__ == "__main__":
    main()
'''
        
        with open(examples_dir / "basic_usage.py", "w") as f:
            f.write(basic_example)
        
        self.log("✅ Usage examples created in examples/")
        return True
    
    def save_deployment_log(self):
        """Save deployment log"""
        log_file = self.project_root / "deployment.log"
        with open(log_file, "w") as f:
            f.write("Gaming Performance Analysis System - Deployment Log\\n")
            f.write("=" * 60 + "\\n\\n")
            for entry in self.deployment_log:
                f.write(entry + "\\n")
        
        self.log(f"📝 Deployment log saved to {log_file}")
    
    def deploy(self):
        """Run complete deployment process"""
        self.log("🚀 Starting Gaming Performance Analysis System Deployment")
        self.log("=" * 60)
        
        steps = [
            ("Python Version Check", self.check_python_version),
            ("Virtual Environment Setup", self.setup_virtual_environment),
            ("Dependency Installation", self.install_dependencies),
            ("System Testing", self.run_system_tests),
            ("Deployment Package Creation", self.create_deployment_package),
            ("Usage Examples Generation", self.generate_usage_examples)
        ]
        
        failed_steps = []
        
        for step_name, step_func in steps:
            self.log(f"\\n🔄 {step_name}...")
            try:
                if step_func():
                    self.log(f"✅ {step_name} completed successfully")
                else:
                    self.log(f"❌ {step_name} failed", "ERROR")
                    failed_steps.append(step_name)
            except Exception as e:
                self.log(f"❌ {step_name} failed with exception: {e}", "ERROR")
                failed_steps.append(step_name)
        
        # Final status
        self.log("\\n" + "=" * 60)
        if not failed_steps:
            self.log("🎉 DEPLOYMENT SUCCESSFUL!")
            self.log("\\n✅ System is ready for production use:")
            self.log("  • All dependencies installed")
            self.log("  • System tests passed")
            self.log("  • Deployment package created")
            self.log("  • Usage examples available")
            
            self.log("\\n🎯 Next Steps:")
            self.log("  1. Review examples/ directory for usage patterns")
            self.log("  2. Run: python examples/basic_usage.py")
            self.log("  3. Integrate with your gaming data source")
            self.log("  4. Customize configuration as needed")
            
        else:
            self.log("❌ DEPLOYMENT FAILED", "ERROR")
            self.log(f"Failed steps: {', '.join(failed_steps)}", "ERROR")
            self.log("Please check the errors above and retry")
        
        # Save log
        self.save_deployment_log()
        
        return len(failed_steps) == 0

def main():
    """Main deployment function"""
    deployer = DeploymentManager()
    success = deployer.deploy()
    return 0 if success else 1

if __name__ == "__main__":
    sys.exit(main())
