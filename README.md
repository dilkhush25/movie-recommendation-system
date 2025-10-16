# Movie Recommendation System

A Python-based movie recommendation system that uses both content-based and collaborative filtering approaches.

## Features

- **Content-Based Filtering**: Recommends movies based on genre and title similarity
- **Collaborative Filtering**: Recommends movies based on user behavior patterns
- **Popular Movies**: Shows trending movies based on ratings
- **Interactive Interface**: Easy-to-use command-line interface

## Installation

1. Install required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Web UI (Recommended)
Launch the interactive web interface:
```bash
streamlit run app.py
```
Or use the launcher:
```bash
python run_ui.py
```

### Basic Demo
Run the basic demonstration:
```bash
python movie_recommender.py
```

### Interactive CLI Mode
For a command-line interactive experience:
```bash
python interactive_recommender.py
```

### Complete Demo
See all features in action:
```bash
python demo.py
```

## How It Works

### Content-Based Filtering
- Uses TF-IDF vectorization on movie genres and titles
- Calculates cosine similarity between movies
- Recommends movies with similar content characteristics

### Collaborative Filtering
- Creates user-movie rating matrix
- Uses Singular Value Decomposition (SVD) for dimensionality reduction
- Finds similar users and recommends movies they liked

### Sample Data
The system includes sample data with:
- 10 popular movies across different genres
- 60 user ratings from 5 different users
- Realistic rating patterns for demonstration

## Example Output

```
🎬 Movie Recommendation System
========================================
Sample data loaded successfully!
Movies: 10
Ratings: 60

📽️ Available Movies:
                    title                   genres  year
    The Shawshank Redemption                    Drama  1994
              The Godfather              Crime|Drama  1972
            The Dark Knight      Action|Crime|Drama  2008
               Pulp Fiction              Crime|Drama  1994
              Forrest Gump            Drama|Romance  1994
```

## Testing

### Run Unit Tests
```bash
python -m pytest test_simple.py -v
```

### Run Comprehensive Test Suite
```bash
python run_tests.py
```

### Test Coverage
- ✅ 15/15 core tests passing
- ✅ Unit tests for all recommendation algorithms
- ✅ Integration tests for complete workflows
- ✅ Performance benchmarks (< 1s per query)
- ✅ Error handling and edge cases

See [TEST_RESULTS.md](TEST_RESULTS.md) for detailed test documentation.

## Extending the System

To use with your own data, modify the `load_sample_data()` method in `MovieRecommender` class:

```python
def load_custom_data(self, movies_file, ratings_file):
    self.movies_df = pd.read_csv(movies_file)
    self.ratings_df = pd.read_csv(ratings_file)
```

Expected data format:
- **Movies**: columns `movie_id`, `title`, `genres`, `year`
- **Ratings**: columns `user_id`, `movie_id`, `rating`
##
 Web UI Features

The Streamlit web interface includes:

### 🏠 Home Dashboard
- System overview with key metrics
- Movie catalog display
- Rating and genre distribution charts

### 🎭 Content-Based Recommendations
- Interactive movie selection
- Visual recommendation cards
- Similarity-based suggestions

### 👥 User-Based Recommendations
- Personalized recommendations by user
- User rating history display
- Predicted ratings for new movies

### 🔥 Popular Movies
- Top-rated movies with interactive gauges
- Detailed statistics and ratings
- Visual rating indicators

### 📊 Analytics & Insights
- Comprehensive system analytics
- User activity patterns
- Movie rating correlations
- Interactive heatmaps and charts

### 🎪 Movie Explorer
- Advanced filtering by genre, year, and rating
- Dynamic movie discovery
- Similar movie suggestions

## Screenshots

The web UI provides an intuitive interface with:
- Clean, modern design with custom styling
- Interactive charts and visualizations
- Responsive layout for different screen sizes
- Real-time recommendations and filtering