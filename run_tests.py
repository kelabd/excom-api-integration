#!/usr/bin/env python3
"""
Simple test runner for Exercise.com API integration tests
"""

import subprocess
import sys
import os

def run_tests(category=None, verbose=False, html_report=False):
    """Run pytest with specified options"""
    
    # Check if pytest is installed
    try:
        import pytest
    except ImportError:
        print("Error: pytest is not installed. Please run: pip install -r requirements.txt")
        return 1
    
    # Build pytest command
    cmd = ["python", "-m", "pytest"]
    
    if verbose:
        cmd.append("-v")
    
    if html_report:
        cmd.append("--html=test_report.html")
        cmd.append("--self-contained-html")
    
    # Add specific test category if specified
    if category:
        if category == "all":
            # Run all tests
            pass
        elif os.path.exists(f"tests/test_{category}.py"):
            cmd.append(f"tests/test_{category}.py")
        else:
            print(f"Error: Test file for category '{category}' not found.")
            print("Available categories:")
            for file in os.listdir("tests"):
                if file.startswith("test_") and file.endswith(".py"):
                    cat_name = file[5:-3]  # Remove "test_" prefix and ".py" suffix
                    print(f"  - {cat_name}")
            return 1
    else:
        # Default: run all tests
        pass
    
    print(f"Running tests with command: {' '.join(cmd)}")
    print("-" * 50)
    
    # Run pytest
    try:
        result = subprocess.run(cmd, check=False)
        return result.returncode
    except KeyboardInterrupt:
        print("\nTests interrupted by user")
        return 1
    except Exception as e:
        print(f"Error running tests: {e}")
        return 1

def main():
    """Main entry point"""
    import argparse
    
    parser = argparse.ArgumentParser(description="Run Exercise.com API integration tests")
    parser.add_argument("category", nargs="?", help="Test category to run (e.g., calendar, exercises, users)")
    parser.add_argument("--verbose", "-v", action="store_true", help="Verbose output")
    parser.add_argument("--html", action="store_true", help="Generate HTML report")
    parser.add_argument("--list", action="store_true", help="List available test categories")
    
    args = parser.parse_args()
    
    if args.list:
        print("Available test categories:")
        for file in sorted(os.listdir("tests")):
            if file.startswith("test_") and file.endswith(".py"):
                cat_name = file[5:-3]  # Remove "test_" prefix and ".py" suffix
                print(f"  - {cat_name}")
        return 0
    
    # Run tests
    return run_tests(
        category=args.category,
        verbose=args.verbose,
        html_report=args.html
    )

if __name__ == "__main__":
    sys.exit(main())
