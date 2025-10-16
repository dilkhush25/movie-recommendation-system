from movie_recommender import MovieRecommender

def demo_all_features():
    """Demonstrate all features of the movie recommendation system"""
    print("🎬 Complete Movie Recommendation System Demo")
    print("=" * 50)
    
    # Initialize recommender
    recommender = MovieRecommender()
    recommender.load_sample_data()
    recommender.prepare_content_based()
    recommender.prepare_collaborative_filtering()
    
    print("\n" + "="*50)
    print("📽️ AVAILABLE MOVIES")
    print("="*50)
    print(recommender.movies_df[['title', 'genres', 'year']].to_string(index=False))
    
    print("\n" + "="*50)
    print("🎯 CONTENT-BASED RECOMMENDATIONS")
    print("="*50)
    
    test_movies = ['The Dark Knight', 'Inception', 'The Matrix']
    for movie in test_movies:
        print(f"\nMovies similar to '{movie}':")
        recs = recommender.get_content_recommendations(movie, 3)
        if isinstance(recs, str):
            print(recs)
        else:
            print(recs.to_string(index=False))
    
    print("\n" + "="*50)
    print("👤 USER-BASED RECOMMENDATIONS")
    print("="*50)
    
    for user_id in [1, 2, 3]:
        print(f"\nRecommendations for User {user_id}:")
        recs = recommender.get_user_recommendations(user_id, 3)
        if isinstance(recs, str):
            print(recs)
        elif recs.empty:
            print("No recommendations available")
        else:
            print(recs.to_string(index=False))
    
    print("\n" + "="*50)
    print("🔥 POPULAR MOVIES")
    print("="*50)
    popular = recommender.get_popular_movies(5)
    print(popular.to_string(index=False))
    
    print("\n" + "="*50)
    print("📊 SYSTEM STATISTICS")
    print("="*50)
    print(f"Total Movies: {len(recommender.movies_df)}")
    print(f"Total Ratings: {len(recommender.ratings_df)}")
    print(f"Unique Users: {recommender.ratings_df['user_id'].nunique()}")
    print(f"Average Rating: {recommender.ratings_df['rating'].mean():.2f}")
    
    # Show rating distribution
    rating_dist = recommender.ratings_df['rating'].value_counts().sort_index()
    print(f"\nRating Distribution:")
    for rating, count in rating_dist.items():
        print(f"  {rating} stars: {count} ratings")

if __name__ == "__main__":
    demo_all_features()