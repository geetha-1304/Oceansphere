#!/usr/bin/env python
"""
OceanSphere AI - Deployment & Setup Automation Script
Run this once to automatically set up the entire platform
"""

import subprocess
import sys
import os
import time
from pathlib import Path

class Colors:
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BLUE = '\033[94m'
    END = '\033[0m'

def print_header(text):
    """Print colored header"""
    print(f"\n{Colors.BLUE}{'='*60}")
    print(f"{text}")
    print(f"{'='*60}{Colors.END}\n")

def print_success(text):
    """Print success message"""
    print(f"{Colors.GREEN}✅ {text}{Colors.END}")

def print_warning(text):
    """Print warning message"""
    print(f"{Colors.YELLOW}⚠️  {text}{Colors.END}")

def print_error(text):
    """Print error message"""
    print(f"{Colors.RED}❌ {text}{Colors.END}")

def run_command(cmd, description):
    """Run command and report result"""
    print(f"Running: {description}...")
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=120)
        if result.returncode == 0:
            print_success(description)
            return True
        else:
            print_warning(f"{description}: {result.stderr[:200]}")
            return False
    except subprocess.TimeoutExpired:
        print_error(f"{description}: Timeout after 120 seconds")
        return False
    except Exception as e:
        print_error(f"{description}: {str(e)}")
        return False

def check_python_version():
    """Verify Python 3.10+"""
    print_header("Checking Python Environment")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 10:
        print_success(f"Python {version.major}.{version.minor}.{version.micro}")
        return True
    else:
        print_error(f"Python 3.10+ required, found {version.major}.{version.minor}")
        return False

def check_dependencies_installed():
    """Check if pip packages are installed"""
    print_header("Checking Installed Packages")
    packages = ['fastapi', 'uvicorn', 'streamlit', 'requests', 'plotly', 'pandas', 'numpy']
    missing = []
    
    for pkg in packages:
        try:
            __import__(pkg.replace('-', '_'))
            print_success(f"{pkg}")
        except ImportError:
            missing.append(pkg)
            print_warning(f"{pkg} (not installed)")
    
    return missing

def install_dependencies():
    """Install required packages"""
    print_header("Installing Required Packages")
    cmd = "pip install fastapi uvicorn streamlit requests plotly pandas numpy"
    return run_command(cmd, "Install pip packages")

def verify_file_structure():
    """Verify all required files exist"""
    print_header("Verifying File Structure")
    required_files = {
        'main.py': 'FastAPI application',
        'frontend.py': 'Streamlit frontend',
        'requirements.txt': 'Dependencies',
        'config.py': 'Configuration',
        'test_api.py': 'API tests',
        'backend/__init__.py': 'Backend package init',
        'backend/dtwin.py': 'Ecosystem simulator',
        'backend/causal.py': 'Causal analyzer',
        'backend/indexer.py': 'Risk scorer',
        'backend/rag.py': 'Q&A engine',
    }
    
    missing = []
    for file_path, description in required_files.items():
        if Path(file_path).exists():
            print_success(f"{file_path}: {description}")
        else:
            missing.append(file_path)
            print_error(f"{file_path}: MISSING!")
    
    return missing

def test_backend():
    """Test backend connectivity"""
    print_header("Testing Backend API")
    try:
        import requests
        response = requests.get('http://127.0.0.1:8000/health', timeout=2)
        if response.status_code == 200:
            print_success("Backend API responding")
            return True
        else:
            print_warning(f"Backend returned {response.status_code}")
            return False
    except:
        print_warning("Backend not yet running (will start now)")
        return False

def run_api_tests():
    """Run the test suite"""
    print_header("Running API Tests")
    return run_command("python test_api.py", "API test suite")

def show_startup_instructions():
    """Show instructions for starting the platform"""
    print_header("Ready to Launch!")
    print(f"""
{Colors.GREEN}OceanSphere AI is configured and ready!{Colors.END}

To start the platform, use these commands:

{Colors.BLUE}Terminal 1 - Backend API{Colors.END}
$ uvicorn main:app --reload --host 127.0.0.1 --port 8000

{Colors.BLUE}Terminal 2 - Frontend UI{Colors.END}
$ streamlit run frontend.py

{Colors.BLUE}Then open your browser:{Colors.END}
🌊 http://localhost:8501

{Colors.YELLOW}Quick Test:{Colors.END}
$ python test_api.py

{Colors.YELLOW}Documentation:{Colors.END}
- README.md ................... Full overview
- GETTING_STARTED.md .......... How to iterate
- ROADMAP.md .................. Future features
- QUICK_REFERENCE.md .......... Command cheatsheet
    """)

def main():
    """Main setup workflow"""
    print(f"\n{Colors.BLUE}{'='*60}")
    print("🌊 OceanSphere AI - Automated Setup")
    print(f"{'='*60}{Colors.END}\n")
    
    checklist = {
        "Python Version": check_python_version(),
        "File Structure": not verify_file_structure(),
        "Dependencies": not check_dependencies_installed(),
    }
    
    if not checklist["Python Version"]:
        print_error("Please upgrade to Python 3.10 or later")
        sys.exit(1)
    
    if not checklist["File Structure"]:
        print_error("Some required files are missing. Check above.")
        sys.exit(1)
    
    if not checklist["Dependencies"]:
        print("Installing missing dependencies...")
        if not install_dependencies():
            print_error("Failed to install dependencies")
            sys.exit(1)
    
    print_header("Environment Check Complete")
    print_success("All checks passed!")
    
    # Show startup info
    show_startup_instructions()
    
    print(f"\n{Colors.GREEN}Setup complete! 🎉{Colors.END}\n")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{Colors.YELLOW}Setup interrupted by user{Colors.END}")
        sys.exit(0)
    except Exception as e:
        print_error(f"Unexpected error: {e}")
        sys.exit(1)
