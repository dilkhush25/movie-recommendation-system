import pytest
import pandas as pd
import numpy as np
from movie_recommender import MovieRecommender


class TestMovieRecommenderSimple:
    """Simplified test suite for the MovieRecommender class"""
    
    def test_initialization(self):
        """Test MovieRecommender initialization"""
        recommender = MovieRecommender()
        assert recommender.movies_df is None
        assert recommender.ratings_df is None
    
    def test_load_sample_data(self):
        """Test loading sample data"""
        recommender = MovieRecommender()
        recommender.load_sample_data()
        
        assert recommender.movies_df is not None
        assert recommender.ratings_df is not None
        assert len(recommender.movies_df) == 10
        assert len(recommender.ratings_df) == 60
    
    def test_prepare_content_based(self):
        """Test content-based system preparation"""
        recommender = MovieRecommender()
        recommender.load_sample_data()
        recommender.prepare_content_based()
        
        assert 'content' in recommender.movies_df.columns
        assert recommender.tfidf_matrix is not None
        assert recommender.content_similarity is not None
    
    def test_prepare_collaborative_filtering(self):
        """Test collaborative filtering system preparation"""
        recommender = MovieRecommender()
        recommender.load_sample_data()
        recommender.prepare_collaborative_filtering()
        
        assert recommender.user_movie_matrix is not None
        assert recommender.svd_model is not None
    
    def test_content_recommendations(self):
        """Test content-based recommendations"""
        recommender = MovieRecommender()
        recommender.load_sample_data()
        recommender.prepare_content_based()
        
        recommendations = recommender.get_content_recommendations('The Dark Knight', 3)
        assert isinstance(recommendations, pd.DataFrame)
        assert len(recommendations) == 3
        assert 'The Dark Knight' not in recommendations['title'].values
    
    def test_content_recommendations_invalid_movie(self):
        """Test content-based recommendations for invalid movie"""
        recommender = MovieRecommender()
        recommender.load_sample_data()
        recommender.prepare_content_based()
        
        result = recommender.get_content_recommendations('Nonexistent Movie', 3)
        assert isinstance(result, str)
        assert 'not found' in result.lower()
    
    def test_user_recommendations(self):
        """Test user-based recommendations"""
        recommender = MovieRecommender()
        recommender.load_sample_data()
        recommender.prepare_collaborative_filtering()
        
        recommendations = recommender.get_user_recommendations(1, 3)
        assert isinstance(recommendations, (pd.DataFrame, str))
        
        if isinstance(recommendations, pd.DataFrame) and not recommendations.empty:
            assert 'predicted_rating' in recommendations.columns
    
    def test_user_recommendations_invalid_user(self):
        """Test user-based recommendations for invalid user"""
        recommender = MovieRecommender()
        recommender.load_sample_data()
        recommender.prepare_collaborative_filtering()
        
        result = recommender.get_user_recommendations(999, 3)
        assert isinstance(result, str)
        assert 'not found' in result.lower()
    
    def test_popular_movies(self):
        """Test popular movies functionality"""
        recommender = MovieRecommender()
        recommender.load_sample_data()
        
        popular = recommender.get_popular_movies(5)
        assert isinstance(popular, pd.DataFrame)
        assert len(popular) <= 5
        assert len(popular) > 0
        
        expected_columns = ['title', 'genres', 'year', 'avg_rating', 'num_ratings']
        assert all(col in popular.columns for col in expected_columns)
    
    def test_data_consistency(self):
        """Test data consistency"""
        recommender = MovieRecommender()
        recommender.load_sample_data()
        
        # Check that all movie IDs in ratings exist in movies
        movie_ids_in_ratings = set(recommender.ratings_df['movie_id'].unique())
        movie_ids_in_movies = set(recommender.movies_df['movie_id'].unique())
        assert movie_ids_in_ratings.issubset(movie_ids_in_movies)
        
        # Check rating ranges
        ratings = recommender.ratings_df['rating'].values
        assert all(1 <= rating <= 5 for rating in ratings)
    
    def test_complete_workflow(self):
        """Test complete recommendation workflow"""
        recommender = MovieRecommender()
        recommender.load_sample_data()
        recommender.prepare_content_based()
        recommender.prepare_collaborative_filtering()
        
        # Test all recommendation types
        content_recs = recommender.get_content_recommendations('Inception', 2)
        assert isinstance(content_recs, pd.DataFrame)
        
        user_recs = recommender.get_user_recommendations(2, 2)
        assert isinstance(user_recs, (pd.DataFrame, str))
        
        popular = recommender.get_popular_movies(3)
        assert isinstance(popular, pd.DataFrame)
    
    def test_performance(self):
        """Test basic performance"""
        import time
        
        recommender = MovieRecommender()
        
        # Test initialization performance
        start_time = time.time()
        recommender.load_sample_data()
        recommender.prepare_content_based()
        recommender.prepare_collaborative_filtering()
        init_time = time.time() - start_time
        
        assert init_time < 5.0  # Should complete within 5 seconds
        
        # Test recommendation performance
        start_time = time.time()
        recommender.get_content_recommendations('The Matrix', 5)
        content_time = time.time() - start_time
        assert content_time < 1.0  # Should complete within 1 second


class TestSystemIntegration:
    """Integration tests for the complete system"""
    
    def test_demo_script(self):
        """Test that demo script runs without errors"""
        try:
            import demo
            demo.demo_all_features()
        except Exception as e:
            pytest.fail(f"Demo script failed: {e}")
    
    def test_interactive_script_import(self):
        """Test that interactive script can be imported"""
        try:
            import interactive_recommender
            assert hasattr(interactive_recommender, 'interactive_demo')
        except Exception as e:
            pytest.fail(f"Interactive script import failed: {e}")
    
    def test_app_import(self):
        """Test that Streamlit app can be imported"""
        try:
            import app
            assert hasattr(app, 'main')
        except Exception as e:
            pytest.fail(f"App import failed: {e}")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])