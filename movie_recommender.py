import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.decomposition import TruncatedSVD
import warnings
warnings.filterwarnings('ignore')

class MovieRecommender:
    def __init__(self):
        self.movies_df = None
        self.ratings_df = None
        self.tfidf_matrix = None
        self.content_similarity = None
        self.user_movie_matrix = None
        self.svd_model = None
        
    def load_sample_data(self):
        """Load sample movie and ratings data"""
        # Sample movies data
        movies_data = {
            'movie_id': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
            'title': [
                'The Shawshank Redemption', 'The Godfather', 'The Dark Knight',
                'Pulp Fiction', 'Forrest Gump', 'Inception', 'The Matrix',
                'Goodfellas', 'The Lord of the Rings', 'Star Wars'
            ],
            'genres': [
                'Drama', 'Crime|Drama', 'Action|Crime|Drama', 'Crime|Drama',
                'Drama|Romance', 'Action|Sci-Fi|Thriller', 'Action|Sci-Fi',
                'Crime|Drama', 'Adventure|Fantasy', 'Adventure|Fantasy|Sci-Fi'
            ],
            'year': [1994, 1972, 2008, 1994, 1994, 2010, 1999, 1990, 2001, 1977]
        }
        
        # Sample ratings data
        ratings_data = {
            'user_id': [1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 4, 5, 5, 5] * 4,
            'movie_id': [1, 2, 3, 1, 4, 5, 2, 3, 6, 1, 7, 8, 4, 9, 10] * 4,
            'rating': [5, 4, 5, 4, 5, 3, 5, 4, 4, 5, 3, 4, 4, 5, 3] * 4
        }
        
        self.movies_df = pd.DataFrame(movies_data)
        self.ratings_df = pd.DataFrame(ratings_data)
        
        print("Sample data loaded successfully!")
        print(f"Movies: {len(self.movies_df)}")
        print(f"Ratings: {len(self.ratings_df)}")
        
    def prepare_content_based(self):
        """Prepare content-based recommendation system"""
        # Combine genres and title for content analysis
        self.movies_df['content'] = self.movies_df['genres'] + ' ' + self.movies_df['title']
        
        # Create TF-IDF matrix
        tfidf = TfidfVectorizer(stop_words='english')
        self.tfidf_matrix = tfidf.fit_transform(self.movies_df['content'])
        
        # Calculate cosine similarity
        self.content_similarity = cosine_similarity(self.tfidf_matrix)
        
        print("Content-based system prepared!") 
       
    def prepare_collaborative_filtering(self):
        """Prepare collaborative filtering system"""
        # Create user-movie matrix
        self.user_movie_matrix = self.ratings_df.pivot_table(
            index='user_id', 
            columns='movie_id', 
            values='rating'
        ).fillna(0)
        
        # Apply SVD for dimensionality reduction
        self.svd_model = TruncatedSVD(n_components=5, random_state=42)
        self.user_features = self.svd_model.fit_transform(self.user_movie_matrix)
        
        print("Collaborative filtering system prepared!")
        
    def get_content_recommendations(self, movie_title, num_recommendations=5):
        """Get recommendations based on movie content similarity"""
        try:
            # Find movie index
            movie_idx = self.movies_df[self.movies_df['title'] == movie_title].index[0]
            
            # Get similarity scores
            sim_scores = list(enumerate(self.content_similarity[movie_idx]))
            sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
            
            # Get top recommendations (excluding the movie itself)
            movie_indices = [i[0] for i in sim_scores[1:num_recommendations+1]]
            
            recommendations = self.movies_df.iloc[movie_indices][['title', 'genres', 'year']]
            return recommendations
            
        except IndexError:
            return f"Movie '{movie_title}' not found in database"
            
    def get_user_recommendations(self, user_id, num_recommendations=5):
        """Get recommendations for a user using collaborative filtering"""
        if user_id not in self.user_movie_matrix.index:
            return f"User {user_id} not found"
            
        # Get user's feature vector
        user_idx = list(self.user_movie_matrix.index).index(user_id)
        user_vector = self.user_features[user_idx].reshape(1, -1)
        
        # Calculate similarity with all users
        user_similarities = cosine_similarity(user_vector, self.user_features)[0]
        
        # Find similar users
        similar_users = np.argsort(user_similarities)[::-1][1:6]  # Top 5 similar users
        
        # Get movies rated highly by similar users
        user_ratings = self.user_movie_matrix.iloc[user_idx]
        unrated_movies = user_ratings[user_ratings == 0].index
        
        recommendations = []
        for movie_id in unrated_movies:
            if len(recommendations) >= num_recommendations:
                break
                
            # Calculate predicted rating based on similar users
            similar_user_ratings = []
            for sim_user_idx in similar_users:
                sim_user_id = self.user_movie_matrix.index[sim_user_idx]
                rating = self.user_movie_matrix.loc[sim_user_id, movie_id]
                if rating > 0:
                    similar_user_ratings.append(rating)
            
            if similar_user_ratings:
                avg_rating = np.mean(similar_user_ratings)
                if avg_rating >= 4.0:  # Only recommend highly rated movies
                    movie_info = self.movies_df[self.movies_df['movie_id'] == movie_id]
                    if not movie_info.empty:
                        recommendations.append({
                            'title': movie_info.iloc[0]['title'],
                            'genres': movie_info.iloc[0]['genres'],
                            'year': movie_info.iloc[0]['year'],
                            'predicted_rating': round(avg_rating, 2)
                        })
        
        return pd.DataFrame(recommendations)
        
    def get_popular_movies(self, num_movies=5):
        """Get most popular movies based on average ratings"""
        movie_stats = self.ratings_df.groupby('movie_id').agg({
            'rating': ['mean', 'count']
        }).round(2)
        
        movie_stats.columns = ['avg_rating', 'num_ratings']
        movie_stats = movie_stats[movie_stats['num_ratings'] >= 3]  # At least 3 ratings
        movie_stats = movie_stats.sort_values('avg_rating', ascending=False)
        
        top_movie_ids = movie_stats.head(num_movies).index
        popular_movies = self.movies_df[self.movies_df['movie_id'].isin(top_movie_ids)]
        
        result = popular_movies.merge(
            movie_stats.reset_index(), 
            on='movie_id'
        )[['title', 'genres', 'year', 'avg_rating', 'num_ratings']]
        
        return result.sort_values('avg_rating', ascending=False)

def main():
    """Demo the movie recommendation system"""
    print("🎬 Movie Recommendation System")
    print("=" * 40)
    
    # Initialize recommender
    recommender = MovieRecommender()
    
    # Load sample data
    recommender.load_sample_data()
    print()
    
    # Prepare both recommendation systems
    recommender.prepare_content_based()
    recommender.prepare_collaborative_filtering()
    print()
    
    # Show available movies
    print("📽️ Available Movies:")
    print(recommender.movies_df[['title', 'genres', 'year']].to_string(index=False))
    print()
    
    # Content-based recommendations
    print("🎯 Content-Based Recommendations")
    print("Movies similar to 'The Dark Knight':")
    content_recs = recommender.get_content_recommendations('The Dark Knight', 3)
    print(content_recs.to_string(index=False))
    print()
    
    # User-based recommendations
    print("👤 User-Based Recommendations")
    print("Recommendations for User 1:")
    user_recs = recommender.get_user_recommendations(1, 3)
    if isinstance(user_recs, pd.DataFrame) and not user_recs.empty:
        print(user_recs.to_string(index=False))
    else:
        print("No recommendations available for this user")
    print()
    
    # Popular movies
    print("🔥 Most Popular Movies:")
    popular = recommender.get_popular_movies(5)
    print(popular.to_string(index=False))

if __name__ == "__main__":
    main()