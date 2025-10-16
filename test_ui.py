#!/usr/bin/env python3
"""
Test script to verify the Streamlit app components work correctly
"""
import sys
import traceback
from movie_recommender import MovieRecommender

def test_recommender_integration():
    """Test that the recommender works with the UI components"""
    print("🧪 Testing Movie Recommender Integration...")
    
    try:
        # Test basic functionality
        recommender = MovieRecommender()
        recommender.load_sample_data()
        recommender.prepare_content_based()
        recommender.prepare_collaborative_filtering()
        
        print("✅ Recommender initialization: PASSED")
        
        # Test content recommendations
        content_recs = recommender.get_content_recommendations('The Dark Knight', 3)
        assert not content_recs.empty, "Content recommendations should not be empty"
        print("✅ Content-based recommendations: PASSED")
        
        # Test user recommendations
        user_recs = recommender.get_user_recommendations(1, 3)
        assert not user_recs.empty, "User recommendations should not be empty"
        print("✅ User-based recommendations: PASSED")
        
        # Test popular movies
        popular = recommender.get_popular_movies(5)
        assert not popular.empty, "Popular movies should not be empty"
        print("✅ Popular movies: PASSED")
        
        return True
        
    except Exception as e:
        print(f"❌ Test failed: {e}")
        traceback.print_exc()
        return False

def test_streamlit_imports():
    """Test that all required packages can be imported"""
    print("\n📦 Testing Package Imports...")
    
    try:
        import streamlit as st
        print("✅ Streamlit: PASSED")
        
        import plotly.express as px
        import plotly.graph_objects as go
        print("✅ Plotly: PASSED")
        
        import pandas as pd
        print("✅ Pandas: PASSED")
        
        return True
        
    except ImportError as e:
        print(f"❌ Import failed: {e}")
        return False

def test_app_components():
    """Test that app.py can be imported without errors"""
    print("\n🎬 Testing App Components...")
    
    try:
        # Test if we can import the app functions
        import app
        print("✅ App import: PASSED")
        
        # Test if we can load the recommender function
        recommender = app.load_recommender()
        print("✅ Recommender loading: PASSED")
        
        return True
        
    except Exception as e:
        print(f"❌ App test failed: {e}")
        traceback.print_exc()
        return False

def main():
    """Run all tests"""
    print("🎬 Movie Recommendation System - UI Test Suite")
    print("=" * 60)
    
    tests = [
        test_streamlit_imports,
        test_recommender_integration,
        test_app_components
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
        print()
    
    print("=" * 60)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! The UI is ready to run.")
        print("\n🚀 To start the web UI, run:")
        print("   streamlit run app.py")
        return 0
    else:
        print("❌ Some tests failed. Please check the errors above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())