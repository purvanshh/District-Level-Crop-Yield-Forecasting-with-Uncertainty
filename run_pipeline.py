"""
Entry point for the crop yield forecasting pipeline.

Usage:
    python run_pipeline.py
"""
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)
warnings.filterwarnings("ignore", category=UserWarning)

from src.pipeline import run_pipeline

if __name__ == "__main__":
    results = run_pipeline()
