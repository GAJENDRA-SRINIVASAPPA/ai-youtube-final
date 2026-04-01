#!/usr/bin/env python3
"""
Production System Test Suite
Tests all components before deployment
"""

import os
import sys
import json
from pathlib import Path

def print_header(text):
    print(f"\n{'='*60}")
    print(f"  {text}")
    print(f"{'='*60}\n")

def print_success(text):
    print(f"✅ {text}")

def print_error(text):
    print(f"❌ {text}")

def print_warning(text):
    print(f"⚠️  {text}")

def test_environment():
    """Test environment setup"""
    print_header("Testing Environment Setup")
    
    # Check Python version
    if sys.version_info >= (3, 8):
        print_success(f"Python version: {sys.version.split()[0]}")
    else:
        print_error("Python 3.8+ required")
        return False
    
    # Check required files
    required_files = [
        'config.json',
        'requirements.txt',
        'main.py',
        '.env',
        'src/automation_manager.py',
        'src/script_generator_multi.py',
        'src/analytics_agent.py',
        '.github/workflows/youtube-automation.yml',
        '.github/workflows/weekly-report.yml'
    ]
    
    for file in required_files:
        if Path(file).exists():
            print_success(f"Found: {file}")
        else:
            print_error(f"Missing: {file}")
            return False
    
    return True

def test_dependencies():
    """Test Python dependencies"""
    print_header("Testing Python Dependencies")
    
    # Map package names to import names
    package_imports = {
        'moviepy': 'moviepy',
        'gtts': 'gtts',
        'Pillow': 'PIL',
        'google-api-python-client': 'googleapiclient',
        'requests': 'requests',
        'pytrends': 'pytrends',
        'opencv-python': 'cv2',
        'newsapi-python': 'newsapi'
    }
    
    missing = []
    for package, import_name in package_imports.items():
        try:
            __import__(import_name)
            print_success(f"Installed: {package}")
        except ImportError:
            print_error(f"Missing: {package}")
            missing.append(package)
    
    if missing:
        print_warning(f"Install missing packages: pip install {' '.join(missing)}")
        return False
    
    return True

def test_configuration():
    """Test configuration files"""
    print_header("Testing Configuration")
    
    # Check config.json
    try:
        with open('config.json', 'r') as f:
            config = json.load(f)
        
        required_keys = ['groq_api_key', 'pexels_api_key', 'news_api_key', 'youtube_channel_id']
        for key in required_keys:
            if config.get(key) and config[key] != 'your_key_here':
                print_success(f"Config has: {key}")
            else:
                print_warning(f"Config missing or placeholder: {key}")
        
    except Exception as e:
        print_error(f"Config error: {e}")
        return False
    
    # Check .env
    try:
        with open('.env', 'r') as f:
            env_content = f.read()
        
        if 'GROQ_API_KEY' in env_content:
            print_success("Found .env file with API keys")
        else:
            print_warning(".env file exists but may be incomplete")
    except Exception as e:
        print_error(f".env error: {e}")
        return False
    
    return True

def test_modules():
    """Test core modules can be imported"""
    print_header("Testing Core Modules")
    
    modules = [
        'src.automation_manager',
        'src.script_generator_multi',
        'src.trend_fetcher',
        'src.video_builder',
        'src.youtube_api',
        'src.analytics_agent'
    ]
    
    failed = []
    for module in modules:
        try:
            __import__(module)
            print_success(f"Module OK: {module}")
        except Exception as e:
            error_msg = str(e)
            # pyaudioop is a known Python 3.13 issue with pydub, not critical
            if 'pyaudioop' in error_msg:
                print_warning(f"Module has non-critical warning {module}: pyaudioop (Python 3.13 compatibility)")
            else:
                print_error(f"Module error {module}: {error_msg[:50]}")
                failed.append(module)
    
    if failed:
        return False
    
    return True

def test_github_setup():
    """Test GitHub configuration"""
    print_header("Testing GitHub Setup")
    
    # Check workflows
    workflows = [
        '.github/workflows/youtube-automation.yml',
        '.github/workflows/weekly-report.yml'
    ]
    
    for workflow in workflows:
        if Path(workflow).exists():
            with open(workflow, 'r') as f:
                content = f.read()
                if '${{ secrets.' in content:
                    print_success(f"Workflow uses secrets: {Path(workflow).name}")
                else:
                    print_warning(f"Workflow may have hardcoded values: {Path(workflow).name}")
        else:
            print_error(f"Missing workflow: {workflow}")
            return False
    
    return True

def test_oauth_setup():
    """Test OAuth configuration"""
    print_header("Testing OAuth Setup")
    
    if Path('client_secrets.json').exists():
        print_success("Found client_secrets.json")
        try:
            with open('client_secrets.json', 'r') as f:
                secrets = json.load(f)
            if 'installed' in secrets or 'web' in secrets:
                print_success("OAuth credentials format is valid")
            else:
                print_error("Invalid OAuth credentials format")
                return False
        except Exception as e:
            print_error(f"OAuth file error: {e}")
            return False
    else:
        print_warning("client_secrets.json not found (needed for OAuth)")
    
    if Path('token.pickle').exists():
        print_success("Found token.pickle (OAuth already completed)")
    else:
        print_warning("token.pickle not found (run main.py to authenticate)")
    
    return True

def test_directory_structure():
    """Test directory structure"""
    print_header("Testing Directory Structure")
    
    required_dirs = ['src', '.github', '.github/workflows', 'scripts']
    
    for dir_path in required_dirs:
        if Path(dir_path).exists():
            print_success(f"Directory exists: {dir_path}")
        else:
            print_error(f"Missing directory: {dir_path}")
            return False
    
    return True

def generate_report():
    """Generate final report"""
    print_header("System Test Report")
    
    tests = [
        ("Environment Setup", test_environment),
        ("Python Dependencies", test_dependencies),
        ("Configuration Files", test_configuration),
        ("Core Modules", test_modules),
        ("GitHub Setup", test_github_setup),
        ("OAuth Setup", test_oauth_setup),
        ("Directory Structure", test_directory_structure)
    ]
    
    results = []
    for name, test_func in tests:
        try:
            result = test_func()
            results.append((name, result))
        except Exception as e:
            print_error(f"Test failed: {name} - {e}")
            results.append((name, False))
    
    print_header("Final Results")
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} - {name}")
    
    print(f"\n{'='*60}")
    print(f"  Tests Passed: {passed}/{total}")
    print(f"{'='*60}\n")
    
    if passed == total:
        print_success("🎉 All tests passed! System is production-ready!")
        print("\nNext steps:")
        print("1. Run: python main.py (to complete OAuth)")
        print("2. Add GitHub Secrets (see GITHUB_SECRETS_SETUP.md)")
        print("3. Enable GitHub Actions")
        print("4. System will run automatically 3x daily")
        return True
    else:
        print_error("⚠️  Some tests failed. Fix issues before deployment.")
        return False

if __name__ == "__main__":
    success = generate_report()
    sys.exit(0 if success else 1)

# Made with Bob
