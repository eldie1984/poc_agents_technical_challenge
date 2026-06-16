"""
Setup validation script for multi-agent POC
Validates code structure and dependencies without requiring API keys
"""

import sys
import importlib.util

def check_module(module_name, file_path):
    """Check if a Python module can be imported"""
    try:
        spec = importlib.util.spec_from_file_location(module_name, file_path)
        if spec and spec.loader:
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            print(f"✅ {module_name}: OK")
            return True
        else:
            print(f"❌ {module_name}: Failed to load spec")
            return False
    except Exception as e:
        print(f"❌ {module_name}: {str(e)}")
        return False

def main():
    print("="*60)
    print("🔍 Multi-Agent POC Setup Validation")
    print("="*60 + "\n")
    
    # Check Python version
    print(f"Python version: {sys.version}")
    if sys.version_info < (3, 9):
        print("⚠️  Warning: Python 3.9+ recommended")
    print()
    
    # Check module structure
    print("Checking module structure:")
    modules = [
        ("config", "config.py"),
        ("agents", "agents.py"),
        ("workflow", "workflow.py"),
        ("main", "main.py")
    ]
    
    all_ok = True
    for module_name, file_path in modules:
        if not check_module(module_name, file_path):
            all_ok = False
    
    print()
    
    # Check dependencies
    print("Checking dependencies:")
    dependencies = [
        "langgraph",
        "langchain",
        "langchain_openai",
        "langchain_community",
        "tavily_python",
        "dotenv"
    ]
    
    for dep in dependencies:
        try:
            importlib.import_module(dep.replace("-", "_"))
            print(f"✅ {dep}: OK")
        except ImportError:
            print(f"❌ {dep}: Not installed")
            all_ok = False
    
    print()
    
    # Check .env file
    print("Checking environment configuration:")
    import os
    if os.path.exists(".env"):
        print("✅ .env file exists")
        from dotenv import load_dotenv
        load_dotenv()
        
        openai_key = os.getenv("OPENAI_API_KEY")
        tavily_key = os.getenv("TAVILY_API_KEY")
        
        if openai_key and openai_key != "your_openai_api_key_here":
            print("✅ OPENAI_API_KEY configured")
        else:
            print("⚠️  OPENAI_API_KEY not configured")
            all_ok = False
        
        if tavily_key and tavily_key != "your_tavily_api_key_here":
            print("✅ TAVILY_API_KEY configured")
        else:
            print("⚠️  TAVILY_API_KEY not configured")
            all_ok = False
    else:
        print("❌ .env file not found")
        print("   Copy .env.example to .env and add your API keys")
        all_ok = False
    
    print()
    print("="*60)
    if all_ok:
        print("✅ All checks passed! Ready to run: python main.py")
    else:
        print("⚠️  Some checks failed. Please fix the issues above.")
    print("="*60)
    
    return 0 if all_ok else 1

if __name__ == "__main__":
    sys.exit(main())
