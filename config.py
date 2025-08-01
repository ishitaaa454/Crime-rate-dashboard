"""
Configuration file for Crime Analysis Dashboard
Contains all settings, constants, and configuration parameters
"""

import os
from pathlib import Path

# Base directory
BASE_DIR = Path(__file__).parent

# Data paths
DATA_DIR = BASE_DIR / "data"
CRIME_DATA_PATH = DATA_DIR / "CrimesOnWomenData1.csv"

# Page configuration
PAGE_CONFIG = {
    "page_title": "Crime Analysis Dashboard",
    "page_icon": "🚨",
    "layout": "wide",
    "initial_sidebar_state": "expanded"
}

# Color schemes
COLORS = {
    "primary": "#1f77b4",
    "secondary": "#ff7f0e",
    "success": "#2ca02c",
    "danger": "#d62728",
    "warning": "#ff7f0e",
    "info": "#17a2b8",
    "light": "#f8f9fa",
    "dark": "#343a40"
}

# Crime categories for analysis
CRIME_CATEGORIES = [
    "Rape",
    "Kidnapping and Abduction cases",
    "Dowry Deaths",
    "Assault against Women",
    "Assault against Modesty of Women",
    "Domestic Violence",
    "Women Trafficking"
]

# States for filtering
INDIAN_STATES = [
    "ANDHRA PRADESH", "ARUNACHAL PRADESH", "ASSAM", "BIHAR", "CHHATTISGARH",
    "GOA", "GUJARAT", "HARYANA", "HIMACHAL PRADESH", "JAMMU & KASHMIR",
    "JHARKHAND", "KARNATAKA", "KERALA", "MADHYA PRADESH", "MAHARASHTRA",
    "MANIPUR", "MEGHALAYA", "MIZORAM", "NAGALAND", "ODISHA", "PUNJAB",
    "RAJASTHAN", "SIKKIM", "TAMIL NADU", "TRIPURA", "UTTAR PRADESH",
    "UTTARAKHAND", "WEST BENGAL", "A & N ISLANDS", "CHANDIGARH",
    "D & N HAVELI", "DAMAN & DIU", "LAKSHADWEEP", "PUDUCHERRY"
]

# Years range
YEARS_RANGE = list(range(2001, 2022))



# Dashboard sections
DASHBOARD_SECTIONS = {
    "overview": "📊 Overview",
    "crime_analysis": "🚨 Crime Analysis",
    "geographic": "🗺️ Geographic Analysis",
    "trends": "📈 Trends & Patterns",
    "predictions": "🔮 Predictions"
} 