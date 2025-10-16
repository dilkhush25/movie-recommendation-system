#!/usr/bin/env python3
"""
Simple launcher for the Movie Recommendation System UI
"""
import subprocess
import sys
import os

def main():
    """Launch the Streamlit UI"""
    print("🎬 Starting Movie Recommendation System UI...")
    print("=" * 50)
    
    try:
        # Run streamlit
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", "app.py",
            "--server.port", "8501",
            "--server.address", "localhost"
        ], check=True)
    except subprocess.CalledProcessError as e:
        print(f"Error launching UI: {e}")
        return 1
    except KeyboardInterrupt:
        print("\n👋 UI stopped by user")
        return 0
    
    return 0

if __name__ == "__main__":
    sys.exit(main())