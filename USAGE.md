# Movie Recommendation System - Usage Guide

## 🚀 Quick Start

### Option 1: Web UI (Recommended)
Launch the interactive web interface with beautiful visualizations:
```bash
streamlit run app.py
```

The web UI will open in your browser at `http://localhost:8501` and includes:
- 🏠 **Home Dashboard** - System overview and statistics
- 🎭 **Content-Based Recommendations** - Find similar movies
- 👥 **User-Based Recommendations** - Personalized suggestions
- 🔥 **Popular Movies** - Top-rated films with interactive gauges
- 📊 **Analytics & Insights** - Comprehensive data analysis
- 🎪 **Movie Explorer** - Advanced filtering and discovery

### Option 2: Command Line Interfaces

#### Complete Demo
See all features in action:
```bash
python demo.py
```

#### Basic Demo
Run the core recommendation system:
```bash
python movie_recommender.py
```

#### Interactive CLI
Menu-driven command line interface:
```bash
python interactive_recommender.py
```

## 🧪 Testing

Verify everything works correctly:
```bash
python test_ui.py
```

## 📁 Project Structure

```
movie-recommendation/
├── app.py                    # Streamlit web UI (main interface)
├── movie_recommender.py      # Core recommendation engine
├── interactive_recommender.py # CLI interface
├── demo.py                   # Complete feature demonstration
├── test_ui.py               # Test suite
├── run_ui.py                # UI launcher script
├── requirements.txt         # Python dependencies
├── README.md               # Project documentation
└── USAGE.md               # This usage guide
```

## 🎯 Features Overview

### Content-Based Filtering
- Uses TF-IDF vectorization and cosine similarity
- Analyzes movie genres and titles
- Finds movies with similar characteristics

### Collaborative Filtering
- Uses Singular Value Decomposition (SVD)
- Analyzes user behavior patterns
- Provides personalized recommendations with predicted ratings

### Popular Movies
- Ranks movies by average user ratings
- Filters by minimum number of ratings
- Shows comprehensive statistics

### Analytics
- User activity patterns
- Rating distributions
- Movie popularity analysis
- Interactive visualizations

## 🎬 Sample Data

The system includes sample data with:
- **10 popular movies** across different genres
- **60 user ratings** from 5 different users
- **Realistic rating patterns** for demonstration

Movies include classics like:
- The Shawshank Redemption
- The Godfather
- The Dark Knight
- Inception
- The Matrix
- And more!

## 🔧 Customization

To use your own movie data, modify the `load_sample_data()` method in the `MovieRecommender` class or create a new loading method:

```python
def load_custom_data(self, movies_file, ratings_file):
    self.movies_df = pd.read_csv(movies_file)
    self.ratings_df = pd.read_csv(ratings_file)
```

Expected CSV format:
- **movies.csv**: `movie_id`, `title`, `genres`, `year`
- **ratings.csv**: `user_id`, `movie_id`, `rating`

## 🎨 Web UI Features

The Streamlit interface provides:
- **Modern Design** - Clean, responsive layout with custom styling
- **Interactive Charts** - Plotly visualizations for data exploration
- **Real-time Filtering** - Dynamic movie discovery and recommendations
- **User-Friendly** - Intuitive navigation and clear information display
- **Comprehensive Analytics** - Deep insights into user behavior and movie trends

## 💡 Tips

1. **Start with the Web UI** for the best experience
2. **Use the Movie Explorer** to discover films by genre, year, or rating
3. **Check Analytics** to understand user patterns and movie trends
4. **Try different users** to see how recommendations vary
5. **Experiment with filters** to find movies matching specific criteria

Enjoy exploring movies with the recommendation system! 🎬✨