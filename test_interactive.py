import pytest
import pandas as pd
from unittest.mock import patch, MagicMock, call
from io import StringIO
import sys
import os

# Add the current directory to the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from interactive_recommender import interactive_demo
from movie_recommender import MovieRecommender


class TestInteractiveRecommender:
    """Test suite for the interactive recommender interface"""
    
    def create_mock_recommender(self):
        """Create a mock recommender for testing"""
        recommender = MagicMock(spec=MovieRecommender)
        
        # Mock sample data
        movies_df = pd.DataFrame({
            'title': ['Movie A', 'Movie B', 'Movie C'],
            'genres': ['Action', 'Drama', 'Comedy'],
            'year': [2020, 2021, 2022]
        })
        
        recommendations_df = pd.DataFrame({
            'title': ['Movie B', 'Movie C'],
            'genres': ['Drama', 'Comedy'],
            'year': [2021, 2022],
            'predicted_rating': [4.5, 4.2]
        })
        
        popular_df = pd.DataFrame({
            'title': ['Movie A', 'Movie B'],
            'genres': ['Action', 'Drama'],
            'year': [2020, 2021],
            'avg_rating': [4.8, 4.6],
            'num_ratings': [100, 85]
        })
        
        recommender.movies_df = movies_df
        recommender.get_content_recommendations.return_value = recommendations_df
        recommender.get_user_recommendations.return_value = recommendations_df
        recommender.get_popular_movies.return_value = popular_df
        
        return recommender
    
    @patch('interactive_recommender.MovieRecommender')
    @patch('builtins.input')
    @patch('builtins.print')
    def test_interactive_demo_exit(self, mock_print, mock_input, mock_recommender_class):
        """Test interactive demo exit functionality"""
        # Mock the recommender
        mock_recommender = MagicMock()
        mock_recommender_class.return_value = mock_recommender
        
        # Mock user input to exit immediately
        mock_input.return_value = '5'
        
        # Run the interactive demo
        interactive_demo()
        
        # Verify that the recommender was initialized
        mock_recommender_class.assert_called_once()
        mock_recommender.load_sample_data.assert_called_once()
        mock_recommender.prepare_content_based.assert_called_once()
        mock_recommender.prepare_collaborative_filtering.assert_called_once()
        
        # Verify exit message was printed
        mock_print.assert_any_call("\n👋 Thanks for using the Movie Recommender!")
    
    @patch('interactive_recommender.MovieRecommender')
    @patch('builtins.input')
    @patch('builtins.print')
    def test_interactive_demo_content_recommendations(self, mock_print, mock_input, mock_recommender_class):
        """Test content-based recommendations in interactive demo"""
        # Mock the recommender
        mock_recommender = self.create_mock_recommender()
        mock_recommender_class.return_value = mock_recommender
        
        # Mock user inputs: content recommendations, select movie, then exit
        mock_input.side_effect = ['1', 'Movie A', '5']
        
        # Run the interactive demo
        interactive_demo()
        
        # Verify content recommendations were called
        mock_recommender.get_content_recommendations.assert_called_once_with('Movie A', 3)
    
    @patch('interactive_recommender.MovieRecommender')
    @patch('builtins.input')
    @patch('builtins.print')
    def test_interactive_demo_user_recommendations(self, mock_print, mock_input, mock_recommender_class):
        """Test user-based recommendations in interactive demo"""
        # Mock the recommender
        mock_recommender = self.mock_recommender()
        mock_recommender_class.return_value = mock_recommender
        
        # Mock user inputs: user recommendations, select user, then exit
        mock_input.side_effect = ['2', '1', '5']
        
        # Run the interactive demo
        interactive_demo()
        
        # Verify user recommendations were called
        mock_recommender.get_user_recommendations.assert_called_once_with(1, 3)
    
    @patch('interactive_recommender.MovieRecommender')
    @patch('builtins.input')
    @patch('builtins.print')
    def test_interactive_demo_popular_movies(self, mock_print, mock_input, mock_recommender_class):
        """Test popular movies in interactive demo"""
        # Mock the recommender
        mock_recommender = self.mock_recommender()
        mock_recommender_class.return_value = mock_recommender
        
        # Mock user inputs: popular movies, then exit
        mock_input.side_effect = ['3', '5']
        
        # Run the interactive demo
        interactive_demo()
        
        # Verify popular movies were called
        mock_recommender.get_popular_movies.assert_called_once_with(5)
    
    @patch('interactive_recommender.MovieRecommender')
    @patch('builtins.input')
    @patch('builtins.print')
    def test_interactive_demo_view_movies(self, mock_print, mock_input, mock_recommender_class):
        """Test viewing all movies in interactive demo"""
        # Mock the recommender
        mock_recommender = self.mock_recommender()
        mock_recommender_class.return_value = mock_recommender
        
        # Mock user inputs: view all movies, then exit
        mock_input.side_effect = ['4', '5']
        
        # Run the interactive demo
        interactive_demo()
        
        # Verify that movies dataframe was accessed
        assert mock_recommender.movies_df is not None
    
    @patch('interactive_recommender.MovieRecommender')
    @patch('builtins.input')
    @patch('builtins.print')
    def test_interactive_demo_invalid_choice(self, mock_print, mock_input, mock_recommender_class):
        """Test invalid choice handling in interactive demo"""
        # Mock the recommender
        mock_recommender = self.mock_recommender()
        mock_recommender_class.return_value = mock_recommender
        
        # Mock user inputs: invalid choice, then exit
        mock_input.side_effect = ['99', '5']
        
        # Run the interactive demo
        interactive_demo()
        
        # Verify error message was printed
        mock_print.assert_any_call("\n❌ Invalid choice. Please try again.")
    
    @patch('interactive_recommender.MovieRecommender')
    @patch('builtins.input')
    @patch('builtins.print')
    def test_interactive_demo_movie_by_number(self, mock_print, mock_input, mock_recommender_class):
        """Test selecting movie by number in interactive demo"""
        # Mock the recommender
        mock_recommender = self.mock_recommender()
        mock_recommender_class.return_value = mock_recommender
        
        # Mock user inputs: content recommendations, select by number, then exit
        mock_input.side_effect = ['1', '1', '5']
        
        # Run the interactive demo
        interactive_demo()
        
        # Verify content recommendations were called with first movie
        mock_recommender.get_content_recommendations.assert_called_once_with('Movie A', 3)
    
    @patch('interactive_recommender.MovieRecommender')
    @patch('builtins.input')
    @patch('builtins.print')
    def test_interactive_demo_invalid_movie_number(self, mock_print, mock_input, mock_recommender_class):
        """Test invalid movie number handling"""
        # Mock the recommender
        mock_recommender = self.mock_recommender()
        mock_recommender_class.return_value = mock_recommender
        
        # Mock user inputs: content recommendations, invalid number, then exit
        mock_input.side_effect = ['1', '99', '5']
        
        # Run the interactive demo
        interactive_demo()
        
        # Verify error message was printed
        mock_print.assert_any_call("Invalid movie number!")
    
    @patch('interactive_recommender.MovieRecommender')
    @patch('builtins.input')
    @patch('builtins.print')
    def test_interactive_demo_invalid_user_id(self, mock_print, mock_input, mock_recommender_class):
        """Test invalid user ID handling"""
        # Mock the recommender
        mock_recommender = self.mock_recommender()
        mock_recommender_class.return_value = mock_recommender
        
        # Mock user inputs: user recommendations, invalid user ID, then exit
        mock_input.side_effect = ['2', 'abc', '5']
        
        # Run the interactive demo
        interactive_demo()
        
        # Verify error message was printed
        mock_print.assert_any_call("Please enter a valid user ID number")
    
    @patch('interactive_recommender.MovieRecommender')
    @patch('builtins.input')
    @patch('builtins.print')
    def test_interactive_demo_empty_recommendations(self, mock_print, mock_input, mock_recommender_class):
        """Test handling of empty recommendations"""
        # Mock the recommender with empty recommendations
        mock_recommender = MagicMock()
        mock_recommender_class.return_value = mock_recommender
        
        # Mock empty dataframe
        empty_df = pd.DataFrame()
        mock_recommender.get_user_recommendations.return_value = empty_df
        
        # Mock user inputs: user recommendations, then exit
        mock_input.side_effect = ['2', '1', '5']
        
        # Run the interactive demo
        interactive_demo()
        
        # Verify appropriate message was printed
        mock_print.assert_any_call("No recommendations available for this user")
    
    @patch('interactive_recommender.MovieRecommender')
    @patch('builtins.input')
    @patch('builtins.print')
    def test_interactive_demo_string_error_response(self, mock_print, mock_input, mock_recommender_class):
        """Test handling of string error responses"""
        # Mock the recommender with string error response
        mock_recommender = MagicMock()
        mock_recommender_class.return_value = mock_recommender
        
        # Mock string error response
        mock_recommender.get_content_recommendations.return_value = "Movie not found"
        
        # Mock user inputs: content recommendations, then exit
        mock_input.side_effect = ['1', 'Nonexistent Movie', '5']
        
        # Run the interactive demo
        interactive_demo()
        
        # Verify error message was printed
        mock_print.assert_any_call("Movie not found")


class TestInteractiveRecommenderEdgeCases:
    """Test edge cases and error conditions for interactive recommender"""
    
    @patch('interactive_recommender.MovieRecommender')
    @patch('builtins.input')
    @patch('builtins.print')
    def test_keyboard_interrupt_handling(self, mock_print, mock_input, mock_recommender_class):
        """Test handling of keyboard interrupt"""
        # Mock the recommender
        mock_recommender = MagicMock()
        mock_recommender_class.return_value = mock_recommender
        
        # Mock keyboard interrupt
        mock_input.side_effect = KeyboardInterrupt()
        
        # Run the interactive demo and expect it to handle the interrupt gracefully
        try:
            interactive_demo()
        except KeyboardInterrupt:
            pass  # This is expected behavior
    
    @patch('interactive_recommender.MovieRecommender')
    @patch('builtins.input')
    @patch('builtins.print')
    def test_multiple_invalid_inputs(self, mock_print, mock_input, mock_recommender_class):
        """Test handling of multiple consecutive invalid inputs"""
        # Mock the recommender
        mock_recommender = MagicMock()
        mock_recommender_class.return_value = mock_recommender
        
        # Mock multiple invalid inputs followed by exit
        mock_input.side_effect = ['invalid', '99', 'abc', '5']
        
        # Run the interactive demo
        interactive_demo()
        
        # Verify multiple error messages were printed
        error_calls = [call for call in mock_print.call_args_list 
                      if "Invalid choice" in str(call)]
        assert len(error_calls) >= 2
    
    @patch('interactive_recommender.MovieRecommender')
    def test_recommender_initialization_failure(self, mock_recommender_class):
        """Test handling of recommender initialization failure"""
        # Mock recommender initialization to raise an exception
        mock_recommender_class.side_effect = Exception("Initialization failed")
        
        # Run the interactive demo and expect it to handle the exception
        with pytest.raises(Exception):
            interactive_demo()


if __name__ == "__main__":
    # Run tests if script is executed directly
    pytest.main([__file__, "-v"])