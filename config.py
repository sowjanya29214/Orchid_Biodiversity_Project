
import os

# Project Configuration
PROJECT_NAME = "Orchid Biodiversity & Conservation"
PAGE_TITLE = "Orchid Biodiversity Explorer"
PAGE_ICON = "🌸"

# Directory Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_DIR = os.path.join(BASE_DIR, "data")
RAW_DATA_DIR = os.path.join(DATA_DIR, "raw")
PROCESSED_DATA_DIR = os.path.join(DATA_DIR, "processed")

ASSETS_DIR = os.path.join(BASE_DIR, "assets")

# Dataset Paths
RAW_DATA_PATH = os.path.join(
    RAW_DATA_DIR,
    "mediterranean_orchids_final_traits_endemicity.csv"
)

CLEANED_DATA_PATH = os.path.join(
    PROCESSED_DATA_DIR,
    "orchid_cleaned.csv"
)

# Background Image
BACKGROUND_IMAGE = os.path.join(
    ASSETS_DIR,
    "orchid_background.png"
)
