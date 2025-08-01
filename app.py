"""
Main Streamlit application for Crime Analysis Dashboard
Entry point for the dashboard application
"""

import streamlit as st
import sys
from pathlib import Path

# Add the project root to Python path
project_root = Path(__file__).parent
sys.path.append(str(project_root))

import config
from pages.overview import render_overview_page
from pages.crime_analysis import render_crime_analysis_page
from pages.geographic_analysis import render_geographic_analysis_page

def main():
    """Main application function"""
    
    # Page configuration
    st.set_page_config(
        page_title=config.PAGE_CONFIG["page_title"],
        page_icon=config.PAGE_CONFIG["page_icon"],
        layout=config.PAGE_CONFIG["layout"],
        initial_sidebar_state=config.PAGE_CONFIG["initial_sidebar_state"]
    )
    
    # Custom CSS for better styling
    st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .sidebar-header {
        font-size: 1.5rem;
        font-weight: bold;
        color: #1f77b4;
        margin-bottom: 1rem;
    }
    .metric-card {
        background-color: #f8f9fa;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
    }
    .info-box {
        background-color: #e3f2fd;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #2196f3;
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Sidebar navigation
    st.sidebar.markdown('<p class="sidebar-header">🚨 Crime Analysis Dashboard</p>', unsafe_allow_html=True)
    
    # Navigation menu
    page = st.sidebar.selectbox(
        "Choose a page:",
        [
            config.DASHBOARD_SECTIONS["overview"],
            config.DASHBOARD_SECTIONS["crime_analysis"],
            "🗺️ Geographic Analysis"
        ]
    )
    
    # Sidebar information
    st.sidebar.markdown("---")
    st.sidebar.markdown("### 📊 About")
    st.sidebar.markdown("""
    This dashboard provides comprehensive analysis of:
    - **Crime Statistics** across Indian states
    - **Air Quality Data** from various cities
    - **Trends and Patterns** in the data
    """)
    
    st.sidebar.markdown("### 🔍 Features")
    st.sidebar.markdown("""
    - Interactive visualizations
    - Filterable data analysis
    - Geographic mapping
    - Statistical insights
    - Data download capabilities
    """)
    
    st.sidebar.markdown("### 📈 Data Sources")
    st.sidebar.markdown("""
    - **Crime Data:** Women crime statistics (2001-2021)
    - **Coverage:** Multiple Indian states
    """)
    
    st.sidebar.markdown("---")
    
    # Footer
    st.sidebar.markdown("### 📞 Contact")
    st.sidebar.markdown("""
    **Developed by:** Data Analysis Team  
    **Version:** 1.0.0  
    **Last Updated:** 2025
    """)
    
    # Main content area
    if page == config.DASHBOARD_SECTIONS["overview"]:
        render_overview_page()
    
    elif page == config.DASHBOARD_SECTIONS["crime_analysis"]:
        render_crime_analysis_page()
    
    elif page == "🗺️ Geographic Analysis":
        render_geographic_analysis_page()
    
    else:
        st.error("Page not found!")

if __name__ == "__main__":
    main()