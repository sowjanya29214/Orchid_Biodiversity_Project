# Orchid Biodiversity & Conservation Project

## Project Overview
The Orchid Biodiversity & Conservation Project is a Python-based data analysis application developed using Streamlit. It explores orchid species, their geographical distribution, biological characteristics, and conservation status through interactive visualizations.

## Objectives
- Analyze orchid biodiversity data.
- Explore orchid species and their characteristics.
- Understand orchid conservation categories.
- Visualize geographical distribution across ecological realms and ecoregions.
- Identify missing values and improve data quality.

## Technologies Used
- Python
- Streamlit
- Pandas
- NumPy
- Plotly
- Matplotlib
- Requests
- HTML and CSS

## Project Structure
```text
Orchid_Biodiversity_Project/
│
├── app.py
├── config.py
├── README.md
├── requirements.txt
│
├── assets/
│   └── orchid_background.png
│
├── data/
│   ├── raw/
│   └── processed/
│
├── pages/
│
├── src/
│   ├── data_loader.py
│   ├── eda.py
│   ├── species_explorer.py
│   ├── orchid_gallery.py
│   └── geographic_explorer.py
│
├── powerbi/
├── reports/
└── sql/
```

## Dataset
The project uses the Mediterranean Orchids dataset.

- Total records: 1,304
- Unique orchid species: 1,304
- Ecological realms: 5
- Ecoregions: 36

The dataset contains information about species, ecological regions, conservation categories, pollination strategies, growth forms, and fire susceptibility.

## Project Modules

### 1. Biodiversity Analysis
Provides interactive visualizations to understand orchid biodiversity and biological characteristics.

### 2. Conservation Analysis
Explores orchid conservation categories and related patterns.

### 3. Species Explorer
Allows users to explore individual orchid species and their information.

### 4. Orchid Gallery
Displays orchid species with images, common names, scientific names, and external information links.

### 5. Geographic Explorer
Shows orchid distribution across geographical realms and ecological regions.

### 6. Data Quality
Displays missing-value reports and visualizations to understand dataset completeness.

## Installation and Setup

### Step 1: Clone or Download the Project
Download the project and open its folder in VS Code.

### Step 2: Create Virtual Environment
```bash
python -m venv venv
```

### Step 3: Activate Virtual Environment
For Windows:
```bash
venv\Scripts\activate
```

### Step 4: Install Required Libraries
```bash
pip install -r requirements.txt
```

### Step 5: Run the Application
```bash
streamlit run app.py
```

The application will open in your default web browser.

## Expected Outcome
An interactive web application that helps users explore orchid biodiversity, understand conservation status, analyze geographical distribution, and inspect data quality.

## Conclusion
This project demonstrates how Python, data analysis, and interactive visualizations can be used to explore biodiversity data and support a better understanding of orchid species and their conservation.