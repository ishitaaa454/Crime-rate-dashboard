"""
Crime Analysis page for Crime Analysis Dashboard
Provides detailed crime statistics and analysis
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

def load_crime_data():
    """Load crime data"""
    try:
        crime_data = pd.read_csv(config.CRIME_DATA_PATH)
        return crime_data
    except Exception as e:
        st.error(f"Error loading crime data: {e}")
        return None

def render_crime_analysis_page():
    """Render the crime analysis page"""
    st.markdown('<h1 class="main-header">🚨 Crime Analysis Dashboard</h1>', unsafe_allow_html=True)
    
    # Load data
    crime_data = load_crime_data()
    
    if crime_data is None:
        st.error("Unable to load crime data. Please check if data files exist.")
        return
    
    # Filters section
    st.subheader("🔍 Filters")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        selected_states = st.multiselect(
            "Select States/UTs:",
            options=sorted(crime_data['State'].unique()),
            default=sorted(crime_data['State'].unique())[:5]
        )
    
    with col2:
        selected_years = st.multiselect(
            "Select Years:",
            options=config.YEARS_RANGE,
            default=config.YEARS_RANGE[-5:]
        )
    
    with col3:
        selected_crimes = st.multiselect(
            "Select Crime Types:",
            options=config.CRIME_CATEGORIES,
            default=config.CRIME_CATEGORIES[:3]
        )
    
    # Filter data
    if selected_states and selected_years and selected_crimes:
        filtered_data = crime_data[
            (crime_data['State'].isin(selected_states)) &
            (crime_data['Year'].isin(selected_years))
        ]
    else:
        filtered_data = crime_data
    
    st.markdown("---")
    
    # Key metrics
    st.subheader("📊 Key Metrics")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        # Calculate total crimes by summing individual crime columns
        crime_columns = ['Rape', 'Kidnapping and Abduction cases', 'Dowry Deaths', 'Assault against Women', 'Assault against Modesty of Women', 'Domestic Violence', 'Women Trafficking']
        filtered_data['Total Crimes'] = filtered_data[crime_columns].sum(axis=1)
        total_crimes = filtered_data['Total Crimes'].sum()
        st.metric(
            label="Total Crimes",
            value=f"{total_crimes:,}",
            delta="📈"
        )
    
    with col2:
        avg_crimes = filtered_data['Total Crimes'].mean()
        st.metric(
            label="Average Crimes",
            value=f"{avg_crimes:.0f}",
            delta="📊"
        )
    
    with col3:
        max_crimes = filtered_data['Total Crimes'].max()
        st.metric(
            label="Highest Record",
            value=f"{max_crimes:,}",
            delta="⚠️"
        )
    
    with col4:
        states_count = filtered_data['State'].nunique()
        st.metric(
            label="States Analyzed",
            value=f"{states_count}",
            delta="🗺️"
        )
    
    st.markdown("---")
    
    # Visualizations
    st.subheader("📈 Crime Trends Analysis")
    
    # Time series analysis
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📅 Yearly Trends")
        yearly_trend = filtered_data.groupby('Year')['Total Crimes'].sum()
        fig = px.line(
            x=yearly_trend.index,
            y=yearly_trend.values,
            title="Crime Trends Over Time",
            labels={'x': 'Year', 'y': 'Total Crimes'}
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("🏆 Top States")
        state_totals = filtered_data.groupby('State')['Total Crimes'].sum().sort_values(ascending=False)
        fig = px.bar(
            x=state_totals.head(10).values,
            y=state_totals.head(10).index,
            orientation='h',
            title="Top 10 States by Total Crimes",
            labels={'x': 'Total Crimes', 'y': 'State'}
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    # Crime type analysis
    st.subheader("🔍 Crime Type Analysis")
    
    # Check if crime type columns exist in the data
    crime_columns = [col for col in crime_data.columns if any(crime in col for crime in config.CRIME_CATEGORIES)]
    
    if crime_columns:
        col1, col2 = st.columns(2)
        
        with col1:
            # Crime type distribution
            crime_totals = {}
            for crime_col in crime_columns:
                if crime_col in filtered_data.columns:
                    crime_totals[crime_col] = filtered_data[crime_col].sum()
            
            if crime_totals:
                fig = px.pie(
                    values=list(crime_totals.values()),
                    names=list(crime_totals.keys()),
                    title="Crime Type Distribution"
                )
                st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Crime type trends
            crime_trends = filtered_data.groupby('Year')[crime_columns].sum()
            fig = px.line(
                crime_trends,
                title="Crime Type Trends Over Time"
            )
            fig.update_layout(height=400)
            st.plotly_chart(fig, use_container_width=True)
    
    # Additional crime type visualizations
    st.subheader("📊 Advanced Crime Type Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Stacked bar chart for crime types by state
        if crime_columns:
            top_states = filtered_data.groupby('State')['Total Crimes'].sum().nlargest(10).index
            top_states_data = filtered_data[filtered_data['State'].isin(top_states)]
            
            fig = px.bar(
                top_states_data,
                x='State',
                y=crime_columns,
                title="Crime Types by Top 10 States",
                barmode='stack'
            )
            fig.update_layout(height=500, xaxis_tickangle=-45)
            st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Radar chart for crime type comparison
        if crime_columns:
            avg_crimes = filtered_data[crime_columns].mean()
            
            fig = px.line_polar(
                r=avg_crimes.values,
                theta=avg_crimes.index,
                line_close=True,
                title="Average Crime Types (Radar Chart)"
            )
            fig.update_layout(height=400)
            st.plotly_chart(fig, use_container_width=True)
    
    # Geographic analysis
    st.subheader("🗺️ Geographic Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # State-wise heatmap
        state_year_data = filtered_data.pivot_table(
            values='Total Crimes',
            index='State',
            columns='Year',
            aggfunc='sum'
        ).fillna(0)
        
        fig = px.imshow(
            state_year_data,
            title="Crime Heatmap by State and Year",
            labels=dict(x="Year", y="State", color="Total Crimes")
        )
        fig.update_layout(height=500)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Regional comparison
        st.subheader("📊 Regional Statistics")
        
        regional_stats = filtered_data.groupby('State').agg({
            'Total Crimes': ['sum', 'mean', 'std']
        }).round(2)
        
        regional_stats.columns = ['Total Crimes', 'Average Crimes', 'Standard Deviation']
        regional_stats = regional_stats.sort_values('Total Crimes', ascending=False)
        
        st.dataframe(regional_stats.head(10), use_container_width=True)
        
        # Additional geographic visualizations
        st.subheader("🗺️ Geographic Distribution")
        
        # Choropleth-style visualization (using bar chart as proxy)
        fig = px.bar(
            x=regional_stats.index,
            y=regional_stats['Total Crimes'],
            title="Total Crimes by State",
            labels={'x': 'State', 'y': 'Total Crimes'}
        )
        fig.update_layout(height=400, xaxis_tickangle=-45)
        st.plotly_chart(fig, use_container_width=True)
    
    # Statistical insights
    st.markdown("---")
    st.subheader("📊 Statistical Insights")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.info("""
        **🔍 Key Insights:**
        - Trend analysis shows crime patterns over time
        - Geographic distribution reveals high-risk areas
        - Crime type analysis helps identify prevalent issues
        - Statistical measures provide quantitative insights
        """)
    
    with col2:
        st.success("""
        **📈 Analysis Features:**
        - Interactive filtering by state, year, and crime type
        - Multi-dimensional visualization
        - Comparative analysis capabilities
        - Export functionality for further analysis
        """)
    
    # Data table
    st.markdown("---")
    st.subheader("📋 Raw Data")
    
    if st.checkbox("Show filtered data table"):
        st.dataframe(filtered_data, use_container_width=True)
        
        # Download button
        csv = filtered_data.to_csv(index=False)
        st.download_button(
            label="Download Filtered Data as CSV",
            data=csv,
            file_name="crime_analysis_data.csv",
            mime="text/csv"
        )
    
    # Additional analysis tables
    st.subheader("📊 Additional Analysis Tables")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Year-wise crime statistics
        st.subheader("📅 Year-wise Crime Statistics")
        year_stats = filtered_data.groupby('Year').agg({
            'Total Crimes': ['sum', 'mean', 'std', 'min', 'max']
        }).round(2)
        year_stats.columns = ['Total', 'Average', 'Std Dev', 'Min', 'Max']
        st.dataframe(year_stats, use_container_width=True)
    
    with col2:
        # State-wise crime statistics
        st.subheader("🏛️ State-wise Crime Statistics")
        state_stats = filtered_data.groupby('State').agg({
            'Total Crimes': ['sum', 'mean', 'std', 'min', 'max']
        }).round(2)
        state_stats.columns = ['Total', 'Average', 'Std Dev', 'Min', 'Max']
        state_stats = state_stats.sort_values('Total', ascending=False)
        st.dataframe(state_stats.head(15), use_container_width=True)
    
    # Correlation analysis
    st.subheader("🔗 Correlation Analysis")
    
    if crime_columns:
        # Calculate correlations between crime types
        correlation_matrix = filtered_data[crime_columns].corr()
        
        fig = px.imshow(
            correlation_matrix,
            title="Correlation Matrix of Crime Types",
            labels=dict(x="Crime Type", y="Crime Type", color="Correlation")
        )
        fig.update_layout(height=500)
        st.plotly_chart(fig, use_container_width=True)
        
        # Correlation table
        st.subheader("📋 Correlation Table")
        st.dataframe(correlation_matrix.round(3), use_container_width=True)
    
    st.markdown("---")
    
    # Footer
    st.markdown("""
    <div style='text-align: center; color: #666; padding: 20px;'>
        <p>🚨 Crime Analysis Dashboard | Comprehensive crime statistics and insights</p>
        <p>Data-driven approach for understanding crime patterns and trends</p>
    </div>
    """, unsafe_allow_html=True) 