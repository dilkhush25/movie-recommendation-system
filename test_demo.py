import pytest
import pandas as pd
from unittest.mock import patch, MagicMock
import sys
import os

# Add the current directory to the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from demo import demo_all_features
from movie_recommender import MovieRecommender


class TestDemo:
    """Test suite for the demo script"""
    
    @pytest.fixture
    def mock_recommender(self):
        """Create a mock recommender for testing"""
        recommender = MagicMock(spec=MovieRecommender)
        
        # Mock dataframes
        movies_df = pd.DataFrame({
            'title': ['Movie A', 'Movie B', 'Movie C'],
            'genres': ['Action', 'Drama', 'Comedy'],
            'year': [2020, 2021, 2022]
        })
        
        ratings_df = pd.DataFrame({
            'user_id': [1, 1, 2, 2, 3, 3],
            'movie_id': [1, 2, 1, 3, 2, 3],
            'rating': [5, 4, 4, 5, 3, 4]
        })
        
        recommendations_df = pd.DataFrame({
            'title': ['Movie B', 'Movie C'],
            'genres': ['Drama', 'Comedy'],
            'year': [2021, 2022]
        })
        
        user_recommendations_df = pd.DataFrame({
            'title': ['Movie B'],
            'genres': ['Drama'],
            'year': [2021],
            'predicted_rating': [4.5]
        })
        
        popular_df = pd.DataFrame({
            'title': ['Movie A', 'Movie B'],
            'genres': ['Action', 'Drama'],
            'year': [2020, 2021],
            'avg_rating': [4.8, 4.6],
            'num_ratings': [100, 85]
        })
        
        # Set up mock returns
        recommender.movies_df = movies_df
        recommender.ratings_df = ratings_df
        recommender.get_content_recommendations.return_value = recommendations_df
        recommender.get_user_recommendations.return_value = user_recommendations_df
        recommender.get_popular_movies.return_value = popular_df
        
        return recommender
    
    @patch('demo.MovieRecommender')
    @patch('builtins.print')
    def test_demo_all_features_execution(self, mock_print, mock_recommender_class):
        """Test that demo_all_features executes without errors"""
        # Mock the recommender
        mock_recommender = self.mock_recommender()
        mock_recommender_class.return_value = mock_recommender
        
        # Run the demo
        demo_all_features()
        
        # Verify that the recommender was initialized properly
        mock_recommender_class.assert_called_once()
        mock_recommender.load_sample_data.assert_called_once()
        mock_recommender.prepare_content_based.assert_called_once()
        mock_recommender.prepare_collaborative_filtering.assert_called_once()
        
        # Verify that the demo header was printed
        mock_print.assert_any_call("🎬 Complete Movie Recommendation System Demo")
    
    @patch('demo.MovieRecommender')
    @patch('builtins.print')
    def test_demo_content_recommendations(self, mock_print, mock_recommender_class):
        """Test content-based recommendations in demo"""
        # Mock the recommender
        mock_recommender = self.mock_recommender()
        mock_recommender_class.return_value = mock_recommender
        
        # Run the demo
        demo_all_features()
        
        # Verify content recommendations were called for test movies
        expected_movies = ['The Dark Knight', 'Inception', 'The Matrix']
        for movie in expected_movies:
            mock_recommender.get_content_recommendations.assert_any_call(movie, 3)
    
    @patch('demo.MovieRecommender')
    @patch('builtins.print')
    def test_demo_user_recommendations(self, mock_print, mock_recommender_class):
        """Test user-based recommendations in demo"""
        # Mock the recommender
        mock_recommender = self.mock_recommender()
        mock_recommender_class.return_value = mock_recommender
        
        # Run the demo
        demo_all_features()
        
        # Verify user recommendations were called for test users
        expected_users = [1, 2, 3]
        for user_id in expected_users:
            mock_recommender.get_user_recommendations.assert_any_call(user_id, 3)
    
    @patch('demo.MovieRecommender')
    @patch('builtins.print')
    def test_demo_popular_movies(self, mock_print, mock_recommender_class):
        """Test popular movies in demo"""
        # Mock the recommender
        mock_recommender = self.mock_recommender()
        mock_recommender_class.return_value = mock_recommender
        
        # Run the demo
        demo_all_features()
        
        # Verify popular movies were called
        mock_recommender.get_popular_movies.assert_called_with(5)
    
    @patch('demo.MovieRecommender')
    @patch('builtins.print')
    def test_demo_statistics_calculation(self, mock_print, mock_recommender_class):
        """Test statistics calculation in demo"""
        # Mock the recommender
        mock_recommender = self.mock_recommender()
        mock_recommender_class.return_value = mock_recommender
        
        # Run the demo
        demo_all_features()
        
        # Verify that statistics were calculated and printed
        mock_print.assert_any_call("Total Movies: 3")
        mock_print.assert_any_call("Total Ratings: 6")
        mock_print.assert_any_call("Unique Users: 3")
    
    @patch('demo.MovieRecommender')
    @patch('builtins.print')
    def test_demo_rating_distribution(self, mock_print, mock_recommender_class):
        """Test rating distribution calculation in demo"""
        # Mock the recommender with specific rating distribution
        mock_recommender = self.mock_recommender()
        mock_recommender_class.return_value = mock_recommender
        
        # Run the demo
        demo_all_features()
        
        # Verify that rating distribution was calculated
        # The mock data has ratings: [5, 4, 4, 5, 3, 4]
        mock_print.assert_any_call("  3 stars: 1 ratings")
        mock_print.assert_any_call("  4 stars: 3 ratings")
        mock_print.assert_any_call("  5 stars: 2 ratings")
    
    @patch('demo.MovieRecommender')
    @patch('builtins.print')
    def test_demo_handles_string_recommendations(self, mock_print, mock_recommender_class):
        """Test demo handles string error responses from recommendations"""
        # Mock the recommender with string error responses
        mock_recommender = MagicMock()
        mock_recommender_class.return_value = mock_recommender
        
        # Mock dataframes
        mock_recommender.movies_df = pd.DataFrame({
            'title': ['Movie A'],
            'genres': ['Action'],
            'year': [2020]
        })
        mock_recommender.ratings_df = pd.DataFrame({
            'user_id': [1],
            'movie_id': [1],
            'rating': [5]
        })
        
        # Mock string error responses
        mock_recommender.get_content_recommendations.return_value = "Movie not found"
        mock_recommender.get_user_recommendations.return_value = "User not found"
        mock_recommender.get_popular_movies.return_value = pd.DataFrame()
        
        # Run the demo - should not crash
        demo_all_features()
        
        # Verify error messages were printed
        mock_print.assert_any_call("Movie not found")
        mock_print.assert_any_call("User not found")
    
    @patch('demo.MovieRecommender')
    @patch('builtins.print')
    def test_demo_handles_empty_recommendations(self, mock_print, mock_recommender_class):
        """Test demo handles empty recommendation dataframes"""
        # Mock the recommender with empty recommendations
        mock_recommender = MagicMock()
        mock_recommender_class.return_value = mock_recommender
        
        # Mock dataframes
        mock_recommender.movies_df = pd.DataFrame({
            'title': ['Movie A'],
            'genres': ['Action'],
            'year': [2020]
        })
        mock_recommender.ratings_df = pd.DataFrame({
            'user_id': [1],
            'movie_id': [1],
            'rating': [5]
        })
        
        # Mock empty dataframes
        empty_df = pd.DataFrame()
        mock_recommender.get_content_recommendations.return_value = empty_df
        mock_recommender.get_user_recommendations.return_value = empty_df
        mock_recommender.get_popular_movies.return_value = empty_df
        
        # Run the demo - should not crash
        demo_all_features()
        
        # Verify that the demo completed
        mock_print.assert_any_call("🎬 Complete Movie Recommendation System Demo")
    
    @patch('demo.MovieRecommender')
    def test_demo_recommender_initialization_error(self, mock_recommender_class):
        """Test demo handles recommender initialization errors"""
        # Mock recommender initialization to raise an exception
        mock_recommender_class.side_effect = Exception("Initialization failed")
        
        # Run the demo and expect it to raise the exception
        with pytest.raises(Exception, match="Initialization failed"):
            demo_all_features()
    
    @patch('demo.MovieRecommender')
    @patch('builtins.print')
    def test_demo_method_call_errors(self, mock_print, mock_recommender_class):
        """Test demo handles method call errors gracefully"""
        # Mock the recommender with method errors
        mock_recommender = MagicMock()
        mock_recommender_class.return_value = mock_recommender
        
        # Mock successful initialization
        mock_recommender.movies_df = pd.DataFrame({'title': ['Movie A'], 'genres': ['Action'], 'year': [2020]})
        mock_recommender.ratings_df = pd.DataFrame({'user_id': [1], 'movie_id': [1], 'rating': [5]})
        
        # Mock method to raise exception
        mock_recommender.get_content_recommendations.side_effect = Exception("Method failed")
        
        # Run the demo and expect it to handle the exception
        with pytest.raises(Exception):
            demo_all_features()


class TestDemoIntegration:
    """Integration tests for the demo script"""
    
    def test_demo_with_real_recommender(self):
        """Test demo with actual MovieRecommender (integration test)"""
        # This test uses the real MovieRecommender to ensure integration works
        try:
            demo_all_features()
        except Exception as e:
            pytest.fail(f"Demo failed with real recommender: {e}")
    
    @patch('builtins.print')
    def test_demo_output_format(self, mock_print):
        """Test that demo produces properly formatted output"""
        # Run the demo
        demo_all_features()
        
        # Check that key sections were printed
        printed_output = [str(call) for call in mock_print.call_args_list]
        output_text = ' '.join(printed_output)
        
        # Verify key sections are present
        assert "AVAILABLE MOVIES" in output_text
        assert "CONTENT-BASED RECOMMENDATIONS" in output_text
        assert "USER-BASED RECOMMENDATIONS" in output_text
        assert "POPULAR MOVIES" in output_text
        assert "SYSTEM STATISTICS" in output_text
    
    def test_demo_performance(self):
        """Test that demo completes within reasonable time"""
        import time
        
        start_time = time.time()
        demo_all_features()
        end_time = time.time()
        
        # Demo should complete within 10 seconds
        assert end_time - start_time < 10.0


if __name__ == "__main__":
    # Run tests if script is executed directly
    pytest.main([__file__, "-v"])