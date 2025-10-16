#!/usr/bin/env python3
"""
Comprehensive test runner for the Movie Recommendation System
"""
import subprocess
import sys
import os
import time
from pathlib import Path


def install_test_dependencies():
    """Install test dependencies if not already installed"""
    print("📦 Installing test dependencies...")
    try:
        subprocess.run([
            sys.executable, "-m", "pip", "install", 
            "pytest>=7.0.0", "pytest-cov>=4.0.0"
        ], check=True, capture_output=True)
        print("✅ Test dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install test dependencies: {e}")
        return False


def run_unit_tests():
    """Run unit tests with coverage"""
    print("\n🧪 Running Unit Tests...")
    print("=" * 50)
    
    try:
        # Run pytest with coverage
        result = subprocess.run([
            sys.executable, "-m", "pytest",
            "test_movie_recommender.py",
            "test_interactive.py", 
            "test_demo.py",
            "-v",
            "--tb=short",
            "--cov=movie_recommender",
            "--cov=interactive_recommender",
            "--cov=demo",
            "--cov-report=term-missing"
        ], capture_output=True, text=True)
        
        print(result.stdout)
        if result.stderr:
            print("Warnings/Errors:")
            print(result.stderr)
        
        return result.returncode == 0
        
    except FileNotFoundError:
        print("❌ pytest not found. Installing...")
        if install_test_dependencies():
            return run_unit_tests()  # Retry after installation
        return False
    except Exception as e:
        print(f"❌ Error running tests: {e}")
        return False


def run_integration_tests():
    """Run integration tests"""
    print("\n🔗 Running Integration Tests...")
    print("=" * 50)
    
    try:
        # Test the complete workflow
        from movie_recommender import MovieRecommender
        
        print("Testing complete recommendation workflow...")
        recommender = MovieRecommender()
        recommender.load_sample_data()
        recommender.prepare_content_based()
        recommender.prepare_collaborative_filtering()
        
        # Test all recommendation types
        content_recs = recommender.get_content_recommendations('The Dark Knight', 3)
        user_recs = recommender.get_user_recommendations(1, 3)
        popular = recommender.get_popular_movies(5)
        
        print("✅ Core recommendation system: PASSED")
        
        # Test demo script
        print("Testing demo script...")
        import demo
        demo.demo_all_features()
        print("✅ Demo script: PASSED")
        
        return True
        
    except Exception as e:
        print(f"❌ Integration test failed: {e}")
        return False


def run_performance_tests():
    """Run performance benchmarks"""
    print("\n⚡ Running Performance Tests...")
    print("=" * 50)
    
    try:
        from movie_recommender import MovieRecommender
        
        # Initialize recommender
        start_time = time.time()
        recommender = MovieRecommender()
        recommender.load_sample_data()
        recommender.prepare_content_based()
        recommender.prepare_collaborative_filtering()
        init_time = time.time() - start_time
        
        print(f"Initialization time: {init_time:.3f}s")
        
        # Test recommendation performance
        start_time = time.time()
        for _ in range(10):
            recommender.get_content_recommendations('The Matrix', 5)
        content_time = (time.time() - start_time) / 10
        
        start_time = time.time()
        for _ in range(10):
            recommender.get_user_recommendations(1, 5)
        user_time = (time.time() - start_time) / 10
        
        start_time = time.time()
        for _ in range(10):
            recommender.get_popular_movies(5)
        popular_time = (time.time() - start_time) / 10
        
        print(f"Content recommendations: {content_time:.3f}s avg")
        print(f"User recommendations: {user_time:.3f}s avg")
        print(f"Popular movies: {popular_time:.3f}s avg")
        
        # Performance thresholds
        if init_time > 5.0:
            print("⚠️  Initialization is slow (>5s)")
        if content_time > 1.0:
            print("⚠️  Content recommendations are slow (>1s)")
        if user_time > 1.0:
            print("⚠️  User recommendations are slow (>1s)")
        if popular_time > 1.0:
            print("⚠️  Popular movies query is slow (>1s)")
        
        print("✅ Performance tests completed")
        return True
        
    except Exception as e:
        print(f"❌ Performance test failed: {e}")
        return False


def run_code_quality_checks():
    """Run code quality checks"""
    print("\n🔍 Running Code Quality Checks...")
    print("=" * 50)
    
    # Check for basic code issues
    python_files = [
        'movie_recommender.py',
        'interactive_recommender.py', 
        'demo.py',
        'app.py'
    ]
    
    issues_found = 0
    
    for file_path in python_files:
        if not os.path.exists(file_path):
            print(f"❌ File not found: {file_path}")
            issues_found += 1
            continue
            
        try:
            # Try to compile the file
            with open(file_path, 'r', encoding='utf-8') as f:
                compile(f.read(), file_path, 'exec')
            print(f"✅ {file_path}: Syntax OK")
            
        except SyntaxError as e:
            print(f"❌ {file_path}: Syntax Error - {e}")
            issues_found += 1
        except Exception as e:
            print(f"⚠️  {file_path}: Warning - {e}")
    
    if issues_found == 0:
        print("✅ All code quality checks passed")
        return True
    else:
        print(f"❌ Found {issues_found} code quality issues")
        return False


def generate_test_report():
    """Generate a comprehensive test report"""
    print("\n📊 Test Report Summary")
    print("=" * 50)
    
    # Count test files
    test_files = list(Path('.').glob('test_*.py'))
    print(f"Test files found: {len(test_files)}")
    
    for test_file in test_files:
        print(f"  - {test_file.name}")
    
    # Check coverage report
    if os.path.exists('htmlcov/index.html'):
        print("📈 Coverage report generated: htmlcov/index.html")
    
    print("\n🎯 Test Categories:")
    print("  - Unit Tests: Core functionality testing")
    print("  - Integration Tests: End-to-end workflow testing") 
    print("  - Performance Tests: Speed and efficiency benchmarks")
    print("  - Code Quality: Syntax and structure validation")


def main():
    """Run all tests and generate report"""
    print("🎬 Movie Recommendation System - Test Suite")
    print("=" * 60)
    
    start_time = time.time()
    
    # Run all test categories
    results = {
        'unit_tests': run_unit_tests(),
        'integration_tests': run_integration_tests(),
        'performance_tests': run_performance_tests(),
        'code_quality': run_code_quality_checks()
    }
    
    # Generate report
    generate_test_report()
    
    # Summary
    total_time = time.time() - start_time
    passed = sum(results.values())
    total = len(results)
    
    print(f"\n🏁 Test Suite Completed in {total_time:.2f}s")
    print("=" * 60)
    print(f"📊 Results: {passed}/{total} test categories passed")
    
    for category, result in results.items():
        status = "✅ PASSED" if result else "❌ FAILED"
        print(f"  {category.replace('_', ' ').title()}: {status}")
    
    if passed == total:
        print("\n🎉 All tests passed! System is ready for production.")
        return 0
    else:
        print(f"\n⚠️  {total - passed} test categories failed. Please review the issues above.")
        return 1


if __name__ == "__main__":
    sys.exit(main())