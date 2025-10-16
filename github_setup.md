# GitHub Setup Commands

After creating your repository on GitHub, run these commands:

```bash
# Add the remote repository (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/movie-recommendation-system.git

# Push to GitHub
git push -u origin main
```

## Alternative: If you want to use SSH instead of HTTPS:

```bash
# Add SSH remote (replace YOUR_USERNAME with your GitHub username)
git remote add origin git@github.com:YOUR_USERNAME/movie-recommendation-system.git

# Push to GitHub
git push -u origin main
```

## Repository Structure

Your repository will contain:

```
movie-recommendation-system/
├── 📁 Core System
│   ├── movie_recommender.py      # Main recommendation engine
│   ├── demo.py                   # Feature demonstration
│   └── interactive_recommender.py # CLI interface
├── 📁 Web Interface
│   ├── app.py                    # Streamlit web UI
│   └── run_ui.py                 # UI launcher
├── 📁 Testing
│   ├── test_simple.py            # Main unit tests
│   ├── test_movie_recommender.py # Comprehensive tests
│   ├── test_interactive.py       # CLI tests
│   ├── test_demo.py             # Demo tests
│   ├── test_ui.py               # UI validation
│   └── run_tests.py             # Test runner
├── 📁 Documentation
│   ├── README.md                # Main documentation
│   ├── USAGE.md                 # Usage guide
│   ├── TEST_RESULTS.md          # Test documentation
│   └── PROJECT_SUMMARY.md       # Project overview
└── 📁 Configuration
    ├── requirements.txt         # Dependencies
    ├── pytest.ini             # Test configuration
    └── .gitignore              # Git ignore rules
```

## After Pushing

Once pushed, your repository will be available at:
`https://github.com/YOUR_USERNAME/movie-recommendation-system`

## Clone Command for Others

Others can clone your repository with:
```bash
git clone https://github.com/YOUR_USERNAME/movie-recommendation-system.git
```