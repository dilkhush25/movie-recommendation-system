from movie_recommender import MovieRecommender
import pandas as pd

def interactive_demo():
    """Interactive movie recommendation demo"""
    print("🎬 Interactive Movie Recommendation System")
    print("=" * 50)
    
    # Initialize and prepare the recommender
    recommender = MovieRecommender()
    recommender.load_sample_data()
    recommender.prepare_content_based()
    recommender.prepare_collaborative_filtering()
    
    while True:
        print("\n🎯 What would you like to do?")
        print("1. Get content-based recommendations")
        print("2. Get user-based recommendations") 
        print("3. View popular movies")
        print("4. View all available movies")
        print("5. Exit")
        
        choice = input("\nEnter your choice (1-5): ").strip()
        
        if choice == '1':
            print("\n📽️ Available Movies:")
            movies_list = recommender.movies_df['title'].tolist()
            for i, movie in enumerate(movies_list, 1):
                print(f"{i}. {movie}")
            
            movie_input = input("\nEnter movie title (or number): ").strip()
            
            # Check if input is a number
            try:
                movie_num = int(movie_input)
                if 1 <= movie_num <= len(movies_list):
                    movie_title = movies_list[movie_num - 1]
                else:
                    print("Invalid movie number!")
                    continue
            except ValueError:
                movie_title = movie_input
            
            print(f"\n🎯 Movies similar to '{movie_title}':")
            recs = recommender.get_content_recommendations(movie_title, 3)
            if isinstance(recs, pd.DataFrame):
                print(recs.to_string(index=False))
            else:
                print(recs)
                
        elif choice == '2':
            user_id = input("\nEnter user ID (1-5): ").strip()
            try:
                user_id = int(user_id)
                print(f"\n👤 Recommendations for User {user_id}:")
                recs = recommender.get_user_recommendations(user_id, 3)
                if isinstance(recs, pd.DataFrame) and not recs.empty:
                    print(recs.to_string(index=False))
                else:
                    print("No recommendations available for this user")
            except ValueError:
                print("Please enter a valid user ID number")
                
        elif choice == '3':
            print("\n🔥 Most Popular Movies:")
            popular = recommender.get_popular_movies(5)
            print(popular.to_string(index=False))
            
        elif choice == '4':
            print("\n📽️ All Available Movies:")
            print(recommender.movies_df[['title', 'genres', 'year']].to_string(index=False))
            
        elif choice == '5':
            print("\n👋 Thanks for using the Movie Recommender!")
            break
            
        else:
            print("\n❌ Invalid choice. Please try again.")

if __name__ == "__main__":
    interactive_demo()