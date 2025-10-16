import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from movie_recommender import MovieRecommender

# Configure page
st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #FF6B6B;
        text-align: center;
        margin-bottom: 2rem;
    }
    .section-header {
        font-size: 1.5rem;
        color: #4ECDC4;
        margin-top: 2rem;
        margin-bottom: 1rem;
    }
    .movie-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
        border-left: 4px solid #FF6B6B;
    }
    .metric-card {
        background-color: #e8f4f8;
        padding: 1rem;
        border-radius: 10px;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_recommender():
    """Load and prepare the movie recommender system"""
    recommender = MovieRecommender()
    recommender.load_sample_data()
    recommender.prepare_content_based()
    recommender.prepare_collaborative_filtering()
    return recommender

def main():
    # Header
    st.markdown('<h1 class="main-header">🎬 Movie Recommendation System</h1>', unsafe_allow_html=True)
    
    # Load recommender
    with st.spinner("Loading movie recommendation system..."):
        recommender = load_recommender()
    
    # Sidebar
    st.sidebar.markdown("## 🎯 Navigation")
    page = st.sidebar.selectbox(
        "Choose a feature:",
        ["🏠 Home", "🎭 Content-Based Recommendations", "👥 User-Based Recommendations", 
         "🔥 Popular Movies", "📊 Analytics", "🎪 Movie Explorer"]
    )
    
    if page == "🏠 Home":
        show_home(recommender)
    elif page == "🎭 Content-Based Recommendations":
        show_content_recommendations(recommender)
    elif page == "👥 User-Based Recommendations":
        show_user_recommendations(recommender)
    elif page == "🔥 Popular Movies":
        show_popular_movies(recommender)
    elif page == "📊 Analytics":
        show_analytics(recommender)
    elif page == "🎪 Movie Explorer":
        show_movie_explorer(recommender)

def show_home(recommender):
    """Home page with overview"""
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("Total Movies", len(recommender.movies_df))
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("Total Ratings", len(recommender.ratings_df))
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col3:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("Unique Users", recommender.ratings_df['user_id'].nunique())
        st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('<h2 class="section-header">🎬 Available Movies</h2>', unsafe_allow_html=True)
    
    # Display movies in a nice format
    movies_display = recommender.movies_df[['title', 'genres', 'year']].copy()
    st.dataframe(movies_display, use_container_width=True)
    
    # Quick stats
    st.markdown('<h2 class="section-header">📈 Quick Statistics</h2>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Rating distribution
        rating_dist = recommender.ratings_df['rating'].value_counts().sort_index()
        fig = px.bar(
            x=rating_dist.index, 
            y=rating_dist.values,
            title="Rating Distribution",
            labels={'x': 'Rating', 'y': 'Count'},
            color=rating_dist.values,
            color_continuous_scale='viridis'
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Genre distribution
        all_genres = []
        for genres in recommender.movies_df['genres']:
            all_genres.extend(genres.split('|'))
        genre_counts = pd.Series(all_genres).value_counts()
        
        fig = px.pie(
            values=genre_counts.values,
            names=genre_counts.index,
            title="Genre Distribution"
        )
        st.plotly_chart(fig, use_container_width=True)

def show_content_recommendations(recommender):
    """Content-based recommendations page"""
    st.markdown('<h2 class="section-header">🎭 Content-Based Recommendations</h2>', unsafe_allow_html=True)
    
    st.write("Get movie recommendations based on content similarity (genres, titles)")
    
    # Movie selection
    movies = recommender.movies_df['title'].tolist()
    selected_movie = st.selectbox("Select a movie:", movies)
    
    num_recs = st.slider("Number of recommendations:", 1, 8, 5)
    
    if st.button("Get Recommendations", type="primary"):
        with st.spinner("Finding similar movies..."):
            recommendations = recommender.get_content_recommendations(selected_movie, num_recs)
            
            if isinstance(recommendations, str):
                st.error(recommendations)
            else:
                st.success(f"Movies similar to '{selected_movie}':")
                
                # Display recommendations in cards
                for idx, row in recommendations.iterrows():
                    st.markdown(f"""
                    <div class="movie-card">
                        <h4>🎬 {row['title']}</h4>
                        <p><strong>Genres:</strong> {row['genres']}</p>
                        <p><strong>Year:</strong> {row['year']}</p>
                    </div>
                    """, unsafe_allow_html=True)

def show_user_recommendations(recommender):
    """User-based recommendations page"""
    st.markdown('<h2 class="section-header">👥 User-Based Recommendations</h2>', unsafe_allow_html=True)
    
    st.write("Get personalized recommendations based on user behavior patterns")
    
    # User selection
    users = sorted(recommender.ratings_df['user_id'].unique())
    selected_user = st.selectbox("Select a user:", users)
    
    num_recs = st.slider("Number of recommendations:", 1, 8, 5, key="user_recs")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        if st.button("Get User Recommendations", type="primary"):
            with st.spinner("Analyzing user preferences..."):
                recommendations = recommender.get_user_recommendations(selected_user, num_recs)
                
                if isinstance(recommendations, str):
                    st.error(recommendations)
                elif recommendations.empty:
                    st.warning("No recommendations available for this user")
                else:
                    st.success(f"Personalized recommendations for User {selected_user}:")
                    
                    for idx, row in recommendations.iterrows():
                        st.markdown(f"""
                        <div class="movie-card">
                            <h4>🎬 {row['title']}</h4>
                            <p><strong>Genres:</strong> {row['genres']}</p>
                            <p><strong>Year:</strong> {row['year']}</p>
                            <p><strong>Predicted Rating:</strong> ⭐ {row['predicted_rating']}</p>
                        </div>
                        """, unsafe_allow_html=True)
    
    with col2:
        # Show user's rating history
        st.markdown("### User's Rating History")
        user_ratings = recommender.ratings_df[recommender.ratings_df['user_id'] == selected_user]
        user_movies = user_ratings.merge(recommender.movies_df, on='movie_id')
        
        if not user_movies.empty:
            for _, row in user_movies.iterrows():
                rating_stars = "⭐" * int(row['rating'])
                st.write(f"**{row['title']}** - {rating_stars} ({row['rating']})")
        else:
            st.write("No ratings found for this user")

def show_popular_movies(recommender):
    """Popular movies page"""
    st.markdown('<h2 class="section-header">🔥 Popular Movies</h2>', unsafe_allow_html=True)
    
    st.write("Discover the most popular movies based on user ratings")
    
    num_movies = st.slider("Number of popular movies to show:", 1, 10, 5)
    
    popular_movies = recommender.get_popular_movies(num_movies)
    
    # Display as cards with ratings
    for idx, row in popular_movies.iterrows():
        col1, col2 = st.columns([3, 1])
        
        with col1:
            st.markdown(f"""
            <div class="movie-card">
                <h4>🏆 {row['title']}</h4>
                <p><strong>Genres:</strong> {row['genres']}</p>
                <p><strong>Year:</strong> {row['year']}</p>
                <p><strong>Average Rating:</strong> ⭐ {row['avg_rating']}</p>
                <p><strong>Number of Ratings:</strong> {row['num_ratings']}</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            # Rating gauge
            fig = go.Figure(go.Indicator(
                mode = "gauge+number",
                value = row['avg_rating'],
                domain = {'x': [0, 1], 'y': [0, 1]},
                title = {'text': "Rating"},
                gauge = {
                    'axis': {'range': [None, 5]},
                    'bar': {'color': "darkblue"},
                    'steps': [
                        {'range': [0, 2.5], 'color': "lightgray"},
                        {'range': [2.5, 4], 'color': "yellow"},
                        {'range': [4, 5], 'color': "green"}
                    ],
                    'threshold': {
                        'line': {'color': "red", 'width': 4},
                        'thickness': 0.75,
                        'value': 4.5
                    }
                }
            ))
            fig.update_layout(height=200, margin=dict(l=20, r=20, t=40, b=20))
            st.plotly_chart(fig, use_container_width=True)

def show_analytics(recommender):
    """Analytics and insights page"""
    st.markdown('<h2 class="section-header">📊 Analytics & Insights</h2>', unsafe_allow_html=True)
    
    # Overall statistics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        avg_rating = recommender.ratings_df['rating'].mean()
        st.metric("Average Rating", f"{avg_rating:.2f}")
    
    with col2:
        total_ratings = len(recommender.ratings_df)
        st.metric("Total Ratings", total_ratings)
    
    with col3:
        unique_users = recommender.ratings_df['user_id'].nunique()
        st.metric("Active Users", unique_users)
    
    with col4:
        ratings_per_user = total_ratings / unique_users
        st.metric("Ratings per User", f"{ratings_per_user:.1f}")
    
    # Detailed analytics
    col1, col2 = st.columns(2)
    
    with col1:
        # Movie ratings analysis
        st.subheader("📈 Movie Ratings Analysis")
        movie_stats = recommender.ratings_df.groupby('movie_id').agg({
            'rating': ['mean', 'count', 'std']
        }).round(2)
        movie_stats.columns = ['avg_rating', 'num_ratings', 'rating_std']
        movie_stats = movie_stats.merge(
            recommender.movies_df[['movie_id', 'title']], 
            left_index=True, 
            right_on='movie_id'
        )
        
        fig = px.scatter(
            movie_stats,
            x='num_ratings',
            y='avg_rating',
            size='rating_std',
            hover_name='title',
            title="Movie Ratings: Popularity vs Quality",
            labels={'num_ratings': 'Number of Ratings', 'avg_rating': 'Average Rating'}
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # User activity analysis
        st.subheader("👥 User Activity Analysis")
        user_stats = recommender.ratings_df.groupby('user_id').agg({
            'rating': ['count', 'mean']
        }).round(2)
        user_stats.columns = ['num_ratings', 'avg_rating']
        
        fig = px.bar(
            x=user_stats.index,
            y=user_stats['num_ratings'],
            title="User Activity (Number of Ratings)",
            labels={'x': 'User ID', 'y': 'Number of Ratings'},
            color=user_stats['avg_rating'],
            color_continuous_scale='viridis'
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # Rating patterns
    st.subheader("🎯 Rating Patterns")
    
    # Heatmap of user-movie ratings
    pivot_ratings = recommender.ratings_df.pivot_table(
        index='user_id', 
        columns='movie_id', 
        values='rating', 
        fill_value=0
    )
    
    # Map movie IDs to titles for better readability
    movie_titles = {row['movie_id']: row['title'][:15] + '...' if len(row['title']) > 15 else row['title'] 
                   for _, row in recommender.movies_df.iterrows()}
    
    pivot_ratings.columns = [movie_titles.get(col, str(col)) for col in pivot_ratings.columns]
    
    fig = px.imshow(
        pivot_ratings.values,
        x=pivot_ratings.columns,
        y=[f"User {i}" for i in pivot_ratings.index],
        title="User-Movie Rating Matrix",
        color_continuous_scale='RdYlBu_r',
        aspect='auto'
    )
    fig.update_layout(height=400)
    st.plotly_chart(fig, use_container_width=True)

def show_movie_explorer(recommender):
    """Movie explorer page"""
    st.markdown('<h2 class="section-header">🎪 Movie Explorer</h2>', unsafe_allow_html=True)
    
    st.write("Explore movies by different criteria")
    
    # Filters
    col1, col2, col3 = st.columns(3)
    
    with col1:
        # Genre filter
        all_genres = set()
        for genres in recommender.movies_df['genres']:
            all_genres.update(genres.split('|'))
        selected_genres = st.multiselect("Filter by Genre:", sorted(all_genres))
    
    with col2:
        # Year filter
        min_year = int(recommender.movies_df['year'].min())
        max_year = int(recommender.movies_df['year'].max())
        year_range = st.slider("Year Range:", min_year, max_year, (min_year, max_year))
    
    with col3:
        # Rating filter
        min_rating = st.slider("Minimum Average Rating:", 0.0, 5.0, 0.0, 0.1)
    
    # Apply filters
    filtered_movies = recommender.movies_df.copy()
    
    # Filter by genre
    if selected_genres:
        mask = filtered_movies['genres'].apply(
            lambda x: any(genre in x.split('|') for genre in selected_genres)
        )
        filtered_movies = filtered_movies[mask]
    
    # Filter by year
    filtered_movies = filtered_movies[
        (filtered_movies['year'] >= year_range[0]) & 
        (filtered_movies['year'] <= year_range[1])
    ]
    
    # Add rating information
    movie_ratings = recommender.ratings_df.groupby('movie_id')['rating'].mean().reset_index()
    movie_ratings.columns = ['movie_id', 'avg_rating']
    filtered_movies = filtered_movies.merge(movie_ratings, on='movie_id', how='left')
    filtered_movies['avg_rating'] = filtered_movies['avg_rating'].fillna(0)
    
    # Filter by rating
    filtered_movies = filtered_movies[filtered_movies['avg_rating'] >= min_rating]
    
    st.write(f"Found {len(filtered_movies)} movies matching your criteria:")
    
    # Display filtered movies
    if not filtered_movies.empty:
        for _, movie in filtered_movies.iterrows():
            col1, col2 = st.columns([3, 1])
            
            with col1:
                rating_stars = "⭐" * int(movie['avg_rating']) if movie['avg_rating'] > 0 else "No ratings"
                st.markdown(f"""
                <div class="movie-card">
                    <h4>🎬 {movie['title']}</h4>
                    <p><strong>Genres:</strong> {movie['genres']}</p>
                    <p><strong>Year:</strong> {movie['year']}</p>
                    <p><strong>Rating:</strong> {rating_stars} ({movie['avg_rating']:.1f})</p>
                </div>
                """, unsafe_allow_html=True)
            
            with col2:
                if st.button(f"Get Similar Movies", key=f"similar_{movie['movie_id']}"):
                    similar = recommender.get_content_recommendations(movie['title'], 3)
                    if isinstance(similar, pd.DataFrame):
                        st.write("Similar movies:")
                        for _, sim_movie in similar.iterrows():
                            st.write(f"• {sim_movie['title']}")
    else:
        st.warning("No movies match your criteria. Try adjusting the filters.")

if __name__ == "__main__":
    main()