"""
Overview page for Crime Analysis Dashboard
Displays general overview and key metrics
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path
import sys

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.append(str(project_root))

import config

def load_data():
    """Load crime data"""
    try:
        crime_data = pd.read_csv(config.CRIME_DATA_PATH)
        return crime_data
    except Exception as e:
        st.error(f"Error loading data: {e}")
        return None

def render_overview_page():
    """Render the overview page"""
    st.markdown('<h1 class="main-header">📊 Crime Analysis Dashboard Overview</h1>', unsafe_allow_html=True)
    
    # Load data
    crime_data = load_data()
    
    if crime_data is None:
        st.error("Unable to load data. Please check if data files exist.")
        return
    
    # Key metrics row
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            label="Total Crime Records",
            value=f"{len(crime_data):,}",
            delta="📈"
        )
    
    with col2:
        st.metric(
            label="States Covered",
            value=f"{crime_data['State'].nunique()}",
            delta="🗺️"
        )
    
    with col3:
        st.metric(
            label="Years of Data",
            value=f"{crime_data['Year'].nunique()}",
            delta="📅"
        )
    
    with col4:
        st.metric(
            label="Years of Data",
            value=f"{crime_data['Year'].max() - crime_data['Year'].min() + 1}",
            delta="📅"
        )
    
    st.markdown("---")
    
    # Data overview section
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📋 Crime Data Overview")
        st.write(f"**Dataset:** Crimes against women in India")
        st.write(f"**Time Period:** {crime_data['Year'].min()} - {crime_data['Year'].max()}")
        st.write(f"**Geographic Coverage:** {crime_data['State'].nunique()} states/UTs")
        st.write(f"**Crime Categories:** {len(config.CRIME_CATEGORIES)} types")
        
        # Top states by total crimes
        st.subheader("🏆 Top 5 States by Total Crimes")
        # Calculate total crimes by summing individual crime columns
        crime_columns = ['Rape', 'Kidnapping and Abduction cases', 'Dowry Deaths', 'Assault against Women', 'Assault against Modesty of Women', 'Domestic Violence', 'Women Trafficking']
        crime_data['Total Crimes'] = crime_data[crime_columns].sum(axis=1)
        state_totals = crime_data.groupby('State')['Total Crimes'].sum().sort_values(ascending=False)
        fig = px.bar(
            x=state_totals.head(5).values,
            y=state_totals.head(5).index,
            orientation='h',
            title="Top 5 States by Total Crimes",
            labels={'x': 'Total Crimes', 'y': 'State'}
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("📊 Crime Statistics Overview")
        st.write(f"**Total Records:** {len(crime_data):,}")
        st.write(f"**Average Crimes per State:** {crime_data['Total Crimes'].mean():.0f}")
        st.write(f"**Highest Crime Year:** {crime_data.groupby('Year')['Total Crimes'].sum().idxmax()}")
        st.write(f"**Lowest Crime Year:** {crime_data.groupby('Year')['Total Crimes'].sum().idxmin()}")
        
        # Crime type distribution
        crime_totals = crime_data[crime_columns].sum().sort_values(ascending=False)
        fig = px.pie(
            values=crime_totals.values,
            names=crime_totals.index,
            title="Crime Type Distribution"
        )
        st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # Recent trends
    st.subheader("📈 Recent Trends (Last 5 Years)")
    
    if 'Year' in crime_data.columns:
        recent_data = crime_data[crime_data['Year'] >= crime_data['Year'].max() - 5]
        yearly_trend = recent_data.groupby('Year')['Total Crimes'].sum()
        
        # Line chart for crime trends
        fig = px.line(
            x=yearly_trend.index,
            y=yearly_trend.values,
            title="Crime Trends Over Last 5 Years",
            labels={'x': 'Year', 'y': 'Total Crimes'}
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
        
        # Area chart for crime trends
        fig2 = px.area(
            x=yearly_trend.index,
            y=yearly_trend.values,
            title="Crime Trends Area Chart",
            labels={'x': 'Year', 'y': 'Total Crimes'}
        )
        fig2.update_layout(height=400)
        st.plotly_chart(fig2, use_container_width=True)
    
    # Quick insights
    st.subheader("💡 Quick Insights")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.info("""
        **🔍 Key Findings:**
        - Comprehensive crime data across Indian states
        - Multi-year trend analysis available
        - Geographic distribution insights
        - Crime type pattern analysis
        """)
    
    with col2:
        st.success("""
        **📊 Analysis Features:**
        - Interactive visualizations
        - State-wise comparisons
        - Time series analysis
        - Statistical insights
        - Data export capabilities
        """)
    
    # Additional detailed analysis
    st.subheader("📊 Detailed Analysis Tables")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Crime statistics summary table
        st.subheader("📋 Crime Statistics Summary")
        crime_summary = crime_data.groupby('State').agg({
            'Total Crimes': ['sum', 'mean', 'std', 'min', 'max']
        }).round(2)
        crime_summary.columns = ['Total', 'Average', 'Std Dev', 'Minimum', 'Maximum']
        crime_summary = crime_summary.sort_values('Total', ascending=False)
        st.dataframe(crime_summary.head(10), use_container_width=True)
    
    with col2:
        # Year-wise statistics
        st.subheader("📅 Year-wise Statistics")
        year_summary = crime_data.groupby('Year').agg({
            'Total Crimes': ['sum', 'mean', 'std']
        }).round(2)
        year_summary.columns = ['Total Crimes', 'Average per State', 'Std Dev']
        st.dataframe(year_summary, use_container_width=True)
    
    # Crime type analysis
    st.subheader("🔍 Crime Type Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Crime type totals
        crime_columns = ['Rape', 'Kidnapping and Abduction cases', 'Dowry Deaths', 'Assault against Women', 'Assault against Modesty of Women', 'Domestic Violence', 'Women Trafficking']
        crime_totals = crime_data[crime_columns].sum().sort_values(ascending=False)
        
        fig = px.bar(
            x=crime_totals.values,
            y=crime_totals.index,
            orientation='h',
            title="Total Crimes by Type",
            labels={'x': 'Total Cases', 'y': 'Crime Type'}
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Crime type heatmap
        crime_type_data = crime_data.groupby('State')[crime_columns].mean()
        fig = px.imshow(
            crime_type_data,
            title="Crime Types by State (Average)",
            labels=dict(x="Crime Type", y="State", color="Average Cases")
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # Footer
    st.markdown("""
    <div style='text-align: center; color: #666; padding: 20px;'>
        <p>🚨 Crime Analysis Dashboard | Data-driven insights for better understanding</p>
        <p>Developed with ❤️ using Streamlit and Plotly</p>
    </div>
    """, unsafe_allow_html=True) 