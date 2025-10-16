import pytest
import pandas as pd
import numpy as np
from unittest.mock import patch, MagicMock
import sys
import os

# Add the current directory to the path so we can import our modules
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from movie_recommender import MovieRecommender


class TestMovieRecommender:
    """Test suite for the MovieRecommender class"""
    
    @pytest.fixture
    def recommender(self):
        """Create a MovieRecommender instance for testing"""
        return MovieRecommender()
    
    @pytest.fixture
    def loaded_recommender(self):
        """Create a fully loaded MovieRecommender instance"""
        recommender = MovieRecommender()
        recommender.load_sample_data()
        recommender.prepare_content_based()
        recommender.prepare_collaborative_filtering()
        return recommender
    
    def test_init(self, recommender):
        """Test MovieRecommender initialization"""
        assert recommender.movies_df is None
        assert recommender.ratings_df is None
        assert recommender.tfidf_matrix is None
        assert recommender.content_similarity is None
        assert recommender.user_movie_matrix is None
        assert recommender.svd_model is None
    
    def test_load_sample_data(self, recommender):
        """Test loading sample data"""
        recommender.load_sample_data()
        
        # Check that dataframes are created
        assert recommender.movies_df is not None
        assert recommender.ratings_df is not None
        
        # Check data structure
        assert len(recommender.movies_df) == 10
        assert len(recommender.ratings_df) == 60
        
        # Check required columns
        expected_movie_columns = ['movie_id', 'title', 'genres', 'year']
        expected_rating_columns = ['user_id', 'movie_id', 'rating']
        
        assert all(col in recommender.movies_df.columns for col in expected_movie_columns)
        assert all(col in recommender.ratings_df.columns for col in expected_rating_columns)
        
        # Check data types and ranges
        assert recommender.ratings_df['rating'].min() >= 1
        assert recommender.ratings_df['rating'].max() <= 5
        assert recommender.movies_df['year'].min() > 1900
        assert recommender.movies_df['year'].max() <= 2025
    
    def test_prepare_content_based(self, recommender):
        """Test content-based system preparation"""
        recommender.load_sample_data()
        recommender.prepare_content_based()
        
        # Check that content column is created
        assert 'content' in recommender.movies_df.columns
        
        # Check that TF-IDF matrix is created
        assert recommender.tfidf_matrix is not None
        assert recommender.tfidf_matrix.shape[0] == len(recommender.movies_df)
        
        # Check that similarity matrix is created
        assert recommender.content_similarity is not None
        assert recommender.content_similarity.shape == (10, 10)
        
        # Check that similarity matrix is symmetric
        np.testing.assert_array_almost_equal(
            recommender.content_similarity, 
            recommender.content_similarity.T
        )
        
        # Check diagonal elements are 1 (self-similarity)
        np.testing.assert_array_almost_equal(
            np.diag(recommender.content_similarity), 
            np.ones(10)
        )
    
    def test_prepare_collaborative_filtering(self, recommender):
        """Test collaborative filtering system preparation"""
        recommender.load_sample_data()
        recommender.prepare_collaborative_filtering()
        
        # Check that user-movie matrix is created
        assert recommender.user_movie_matrix is not None
        assert recommender.user_movie_matrix.shape[0] == 5  # 5 users
        assert recommender.user_movie_matrix.shape[1] == 10  # 10 movies
        
        # Check that SVD model is created
        assert recommender.svd_model is not None
        assert hasattr(recommender, 'user_features')
        assert recommender.user_features.shape[0] == 5  # 5 users
        assert recommender.user_features.shape[1] == 5  # 5 components
    
    def test_get_content_recommendations_valid_movie(self, loaded_recommender):
        """Test content-based recommendations for valid movie"""
        recommendations = loaded_recommender.get_content_recommendations('The Dark Knight', 3)
        
        # Check return type
        assert isinstance(recommendations, pd.DataFrame)
        
        # Check number of recommendations
        assert len(recommendations) == 3
        
        # Check required columns
        expected_columns = ['title', 'genres', 'year']
        assert all(col in recommendations.columns for col in expected_columns)
        
        # Check that the original movie is not in recommendations
        assert 'The Dark Knight' not in recommendations['title'].values
        
        # Check that all recommendations are different
        assert len(recommendations['title'].unique()) == len(recommendations)
    
    def test_get_content_recommendations_invalid_movie(self, loaded_recommender):
        """Test content-based recommendations for invalid movie"""
        result = loaded_recommender.get_content_recommendations('Nonexistent Movie', 3)
        
        # Should return error message
        assert isinstance(result, str)
        assert 'not found' in result.lower()
    
    def test_get_content_recommendations_edge_cases(self, loaded_recommender):
        """Test content-based recommendations edge cases"""
        # Test with 0 recommendations
        recommendations = loaded_recommender.get_content_recommendations('The Dark Knight', 0)
        assert len(recommendations) == 0
        
        # Test with more recommendations than available movies
        recommendations = loaded_recommender.get_content_recommendations('The Dark Knight', 20)
        assert len(recommendations) == 9  # 10 total - 1 (the movie itself)
    
    def test_get_user_recommendations_valid_user(self, loaded_recommender):
        """Test user-based recommendations for valid user"""
        recommendations = loaded_recommender.get_user_recommendations(1, 3)
        
        # Check return type
        assert isinstance(recommendations, pd.DataFrame)
        
        # Check that we get some recommendations (might be less than requested)
        assert len(recommendations) >= 0
        
        if not recommendations.empty:
            # Check required columns
            expected_columns = ['title', 'genres', 'year', 'predicted_rating']
            assert all(col in recommendations.columns for col in expected_columns)
            
            # Check predicted ratings are reasonable
            assert recommendations['predicted_rating'].min() >= 1.0
            assert recommendations['predicted_rating'].max() <= 5.0
            
            # Check that all recommendations are different
            assert len(recommendations['title'].unique()) == len(recommendations)
    
    def test_get_user_recommendations_invalid_user(self, loaded_recommender):
        """Test user-based recommendations for invalid user"""
        result = loaded_recommender.get_user_recommendations(999, 3)
        
        # Should return error message
        assert isinstance(result, str)
        assert 'not found' in result.lower()
    
    def test_get_popular_movies(self, loaded_recommender):
        """Test popular movies functionality"""
        popular = loaded_recommender.get_popular_movies(5)
        
        # Check return type
        assert isinstance(popular, pd.DataFrame)
        
        # Check number of results
        assert len(popular) <= 5
        assert len(popular) > 0
        
        # Check required columns
        expected_columns = ['title', 'genres', 'year', 'avg_rating', 'num_ratings']
        assert all(col in popular.columns for col in expected_columns)
        
        # Check that results are sorted by rating (descending)
        ratings = popular['avg_rating'].values
        assert all(ratings[i] >= ratings[i+1] for i in range(len(ratings)-1))
        
        # Check rating ranges
        assert popular['avg_rating'].min() >= 1.0
        assert popular['avg_rating'].max() <= 5.0
        assert popular['num_ratings'].min() >= 3  # Minimum threshold
    
    def test_get_popular_movies_edge_cases(self, loaded_recommender):
        """Test popular movies edge cases"""
        # Test with 0 movies
        popular = loaded_recommender.get_popular_movies(0)
        assert len(popular) == 0
        
        # Test with more movies than available
        popular = loaded_recommender.get_popular_movies(100)
        assert len(popular) <= 10  # Maximum available movies
    
    def test_data_consistency(self, loaded_recommender):
        """Test data consistency across the system"""
        # Check that all movie IDs in ratings exist in movies
        movie_ids_in_ratings = set(loaded_recommender.ratings_df['movie_id'].unique())
        movie_ids_in_movies = set(loaded_recommender.movies_df['movie_id'].unique())
        assert movie_ids_in_ratings.issubset(movie_ids_in_movies)
        
        # Check that all user IDs are positive integers
        user_ids = loaded_recommender.ratings_df['user_id'].unique()
        assert all(isinstance(uid, (int, np.integer)) and uid > 0 for uid in user_ids)
        
        # Check that all ratings are in valid range
        ratings = loaded_recommender.ratings_df['rating'].values
        assert all(1 <= rating <= 5 for rating in ratings)
    
    def test_reproducibility(self):
        """Test that results are reproducible"""
        # Create two identical recommenders
        rec1 = MovieRecommender()
        rec1.load_sample_data()
        rec1.prepare_content_based()
        rec1.prepare_collaborative_filtering()
        
        rec2 = MovieRecommender()
        rec2.load_sample_data()
        rec2.prepare_content_based()
        rec2.prepare_collaborative_filtering()
        
        # Test content-based recommendations
        recs1 = rec1.get_content_recommendations('The Dark Knight', 3)
        recs2 = rec2.get_content_recommendations('The Dark Knight', 3)
        pd.testing.assert_frame_equal(recs1, recs2)
        
        # Test popular movies
        pop1 = rec1.get_popular_movies(5)
        pop2 = rec2.get_popular_movies(5)
        pd.testing.assert_frame_equal(pop1, pop2)
    
    def test_memory_efficiency(self, loaded_recommender):
        """Test that the system doesn't use excessive memory"""
        # Check that matrices have reasonable sizes
        assert loaded_recommender.tfidf_matrix.shape[0] == 10
        assert loaded_recommender.content_similarity.shape == (10, 10)
        assert loaded_recommender.user_movie_matrix.shape == (5, 10)
        assert loaded_recommender.user_features.shape == (5, 5)
    
    @patch('builtins.print')
    def test_load_sample_data_output(self, mock_print, recommender):
        """Test that load_sample_data produces expected output"""
        recommender.load_sample_data()
        
        # Check that print was called with expected messages
        mock_print.assert_any_call("Sample data loaded successfully!")
        mock_print.assert_any_call("Movies: 10")
        mock_print.assert_any_call("Ratings: 60")
    
    @patch('builtins.print')
    def test_prepare_systems_output(self, mock_print, recommender):
        """Test that preparation methods produce expected output"""
        recommender.load_sample_data()
        
        recommender.prepare_content_based()
        mock_print.assert_any_call("Content-based system prepared!")
        
        recommender.prepare_collaborative_filtering()
        mock_print.assert_any_call("Collaborative filtering system prepared!")


class TestMovieRecommenderIntegration:
    """Integration tests for the complete movie recommendation workflow"""
    
    def test_complete_workflow(self):
        """Test the complete recommendation workflow"""
        # Initialize
        recommender = MovieRecommender()
        
        # Load data
        recommender.load_sample_data()
        assert recommender.movies_df is not None
        assert recommender.ratings_df is not None
        
        # Prepare systems
        recommender.prepare_content_based()
        recommender.prepare_collaborative_filtering()
        
        # Test all recommendation types
        content_recs = recommender.get_content_recommendations('Inception', 2)
        assert isinstance(content_recs, pd.DataFrame)
        assert len(content_recs) == 2
        
        user_recs = recommender.get_user_recommendations(2, 2)
        assert isinstance(user_recs, (pd.DataFrame, str))
        
        popular = recommender.get_popular_movies(3)
        assert isinstance(popular, pd.DataFrame)
        assert len(popular) <= 3
    
    def test_error_handling(self):
        """Test error handling in various scenarios"""
        recommender = MovieRecommender()
        
        # Test methods before loading data
        with pytest.raises(AttributeError):
            recommender.prepare_content_based()
        
        with pytest.raises(AttributeError):
            recommender.prepare_collaborative_filtering()
    
    def test_performance_benchmarks(self, loaded_recommender):
        """Test that operations complete within reasonable time"""
        import time
        
        # Test content-based recommendations performance
        start_time = time.time()
        loaded_recommender.get_content_recommendations('The Matrix', 5)
        content_time = time.time() - start_time
        assert content_time < 1.0  # Should complete within 1 second
        
        # Test user-based recommendations performance
        start_time = time.time()
        loaded_recommender.get_user_recommendations(1, 5)
        user_time = time.time() - start_time
        assert user_time < 1.0  # Should complete within 1 second
        
        # Test popular movies performance
        start_time = time.time()
        loaded_recommender.get_popular_movies(5)
        popular_time = time.time() - start_time
        assert popular_time < 1.0  # Should complete within 1 second


if __name__ == "__main__":
    # Run tests if script is executed directly
    pytest.main([__file__, "-v"])