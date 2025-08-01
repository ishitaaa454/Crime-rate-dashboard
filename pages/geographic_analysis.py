"""
Geographic Analysis page for Crime Analysis Dashboard
Provides geographical visualizations and maps for crime data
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
from utils.india_coordinates import add_coordinates_to_data

def load_data():
    """Load crime data"""
    try:
        crime_data = pd.read_csv(config.CRIME_DATA_PATH)
        return crime_data
    except Exception as e:
        st.error(f"Error loading data: {e}")
        return None

def render_geographic_analysis_page():
    """Render the geographic analysis page"""
    st.markdown('<h1 class="main-header">🗺️ Geographic Crime Analysis</h1>', unsafe_allow_html=True)
    
    # Load data
    crime_data = load_data()
    
    if crime_data is None:
        st.error("Unable to load data. Please check if data files exist.")
        return
    
    # Calculate total crimes
    crime_columns = ['Rape', 'Kidnapping and Abduction cases', 'Dowry Deaths', 'Assault against Women', 'Assault against Modesty of Women', 'Domestic Violence', 'Women Trafficking']
    crime_data['Total Crimes'] = crime_data[crime_columns].sum(axis=1)
    
    # Add coordinates to data
    crime_data = add_coordinates_to_data(crime_data)
    
    st.info("🗺️ **Geographic Analysis:** This page provides geographical visualizations and maps to understand crime patterns across different states and regions.")
    
    # Filters
    st.subheader("🔍 Geographic Filters")
    col1, col2 = st.columns(2)
    
    with col1:
        selected_years = st.multiselect(
            "Select Years:",
            options=sorted(crime_data['Year'].unique()),
            default=sorted(crime_data['Year'].unique())[-5:]
        )
    
    with col2:
        selected_crimes = st.multiselect(
            "Select Crime Types:",
            options=crime_columns,
            default=crime_columns[:3]
        )
    
    # Filter data
    if selected_years:
        filtered_data = crime_data[crime_data['Year'].isin(selected_years)]
    else:
        filtered_data = crime_data
    
    st.markdown("---")
    
    # Geographic overview
    st.subheader("📊 Geographic Overview")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            label="States Analyzed",
            value=f"{filtered_data['State'].nunique()}",
            delta="🗺️"
        )
    
    with col2:
        st.metric(
            label="Total Crime Records",
            value=f"{len(filtered_data):,}",
            delta="📈"
        )
    
    with col3:
        st.metric(
            label="Average Crimes per State",
            value=f"{filtered_data.groupby('State')['Total Crimes'].sum().mean():.0f}",
            delta="📊"
        )
    
    with col4:
        st.metric(
            label="Highest Crime State",
            value=f"{filtered_data.groupby('State')['Total Crimes'].sum().idxmax()}",
            delta="⚠️"
        )
    
    st.markdown("---")
    
    # State-wise crime distribution
    st.subheader("🏛️ State-wise Crime Distribution")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Horizontal bar chart for state-wise crimes
        state_totals = filtered_data.groupby('State')['Total Crimes'].sum().sort_values(ascending=False)
        
        fig = px.bar(
            x=state_totals.values,
            y=state_totals.index,
            orientation='h',
            title="Total Crimes by State",
            labels={'x': 'Total Crimes', 'y': 'State'}
        )
        fig.update_layout(height=600)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Pie chart for top states
        top_states = state_totals.head(10)
        fig = px.pie(
            values=top_states.values,
            names=top_states.index,
            title="Top 10 States by Crime Rate"
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # India Map with Crime Data
    st.subheader("🗺️ India Crime Map with Scattered Points")
    
    # Aggregate data by state for map visualization
    state_crime_data = filtered_data.groupby('State').agg({
        'Total Crimes': 'sum',
        'latitude': 'first',
        'longitude': 'first'
    }).reset_index()
    
    # Create a proper map using scatter_mapbox with CartoDB
    fig = px.scatter_mapbox(
        state_crime_data,
        lat='latitude',
        lon='longitude',
        size='Total Crimes',
        color='Total Crimes',
        hover_name='State',
        hover_data=['Total Crimes'],
        title="Crime Distribution Across India - Scattered Points",
        mapbox_style="carto-positron",  # Clean map style
        zoom=3,
        center={"lat": 23.5937, "lon": 78.9629},  # Center of India
        size_max=50,  # Maximum point size
        color_continuous_scale='Reds'  # Red color scale for crime intensity
    )
    
    fig.update_layout(
        height=700,
        margin={"r":0,"t":30,"l":0,"b":0},
        mapbox=dict(
            style="carto-positron",
            center=dict(lat=23.5937, lon=78.9629),
            zoom=3
        )
    )
    st.plotly_chart(fig, use_container_width=True)
    
    # Alternative: Interactive Scattered Points Map
    st.subheader("🎯 Interactive Crime Points Map")
    
    # Create an interactive scattered points map
    fig2 = px.scatter_mapbox(
        state_crime_data,
        lat='latitude',
        lon='longitude',
        size='Total Crimes',
        color='Total Crimes',
        hover_name='State',
        hover_data=['Total Crimes'],
        title="Interactive Crime Points - Zoom and Explore",
        mapbox_style="carto-darkmatter",  # Dark theme for better visibility
        zoom=3,
        center={"lat": 23.5937, "lon": 78.9629},
        size_max=60,  # Larger points for better visibility
        color_continuous_scale='Viridis'  # Different color scale
    )
    
    fig2.update_layout(
        height=700,
        margin={"r":0,"t":30,"l":0,"b":0},
        mapbox=dict(
            style="carto-darkmatter",
            center=dict(lat=23.5937, lon=78.9629),
            zoom=3
        )
    )
    st.plotly_chart(fig2, use_container_width=True)
    
    # Additional: Crime Type Scattered Points Map
    st.subheader("🔍 Crime Type Scattered Points Map")
    
    # Create a crime type analysis with geographical positioning
    crime_type_data = filtered_data.groupby(['State']).agg({
        'Rape': 'sum',
        'Kidnapping and Abduction cases': 'sum',
        'Dowry Deaths': 'sum',
        'Assault against Women': 'sum',
        'Assault against Modesty of Women': 'sum',
        'Domestic Violence': 'sum',
        'Women Trafficking': 'sum',
        'latitude': 'first',
        'longitude': 'first'
    }).reset_index()
    
    # Create a map showing different crime types with scattered points
    fig3 = px.scatter_mapbox(
        crime_type_data,
        lat='latitude',
        lon='longitude',
        size='Rape',  # Size based on rape cases
        color='Assault against Women',  # Color based on assault cases
        hover_name='State',
        hover_data=['Rape', 'Kidnapping and Abduction cases', 'Dowry Deaths', 'Assault against Women'],
        title="Crime Type Distribution - Scattered Points Analysis",
        mapbox_style="carto-positron",
        zoom=3,
        center={"lat": 23.5937, "lon": 78.9629},
        size_max=50,
        color_continuous_scale='Blues'  # Blue color scale for assault cases
    )
    
    fig3.update_layout(
        height=700,
        margin={"r":0,"t":30,"l":0,"b":0},
        mapbox=dict(
            style="carto-positron",
            center=dict(lat=23.5937, lon=78.9629),
            zoom=3
        )
    )
    st.plotly_chart(fig3, use_container_width=True)
    
    # Regional analysis
    st.subheader("🌍 Regional Analysis")
    
    # Group states by regions (simplified grouping)
    north_states = ['JAMMU & KASHMIR', 'HIMACHAL PRADESH', 'PUNJAB', 'HARYANA', 'UTTARAKHAND', 'UTTAR PRADESH']
    south_states = ['ANDHRA PRADESH', 'KARNATAKA', 'KERALA', 'TAMIL NADU', 'TELANGANA']
    east_states = ['BIHAR', 'JHARKHAND', 'ODISHA', 'WEST BENGAL', 'ASSAM', 'ARUNACHAL PRADESH', 'MANIPUR', 'MEGHALAYA', 'MIZORAM', 'NAGALAND', 'TRIPURA']
    west_states = ['RAJASTHAN', 'GUJARAT', 'MAHARASHTRA', 'GOA', 'MADHYA PRADESH', 'CHHATTISGARH']
    central_states = ['MADHYA PRADESH', 'CHHATTISGARH']
    ut_states = ['A & N ISLANDS', 'CHANDIGARH', 'D & N HAVELI', 'DAMAN & DIU', 'LAKSHADWEEP', 'PUDUCHERRY']
    
    # Add region column
    def get_region(state):
        if state in north_states:
            return 'North'
        elif state in south_states:
            return 'South'
        elif state in east_states:
            return 'East'
        elif state in west_states:
            return 'West'
        elif state in central_states:
            return 'Central'
        elif state in ut_states:
            return 'Union Territories'
        else:
            return 'Other'
    
    filtered_data['Region'] = filtered_data['State'].apply(get_region)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Regional crime distribution
        regional_totals = filtered_data.groupby('Region')['Total Crimes'].sum().sort_values(ascending=False)
        
        fig = px.bar(
            x=regional_totals.index,
            y=regional_totals.values,
            title="Crime Distribution by Region",
            labels={'x': 'Region', 'y': 'Total Crimes'}
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Regional pie chart
        fig = px.pie(
            values=regional_totals.values,
            names=regional_totals.index,
            title="Regional Crime Distribution"
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # State-wise crime type analysis
    st.subheader("🔍 State-wise Crime Type Analysis")
    
    if selected_crimes:
        col1, col2 = st.columns(2)
        
        with col1:
            # Heatmap of crime types by state
            crime_state_data = filtered_data.groupby('State')[selected_crimes].mean()
            
            fig = px.imshow(
                crime_state_data,
                title="Average Crime Types by State",
                labels=dict(x="Crime Type", y="State", color="Average Cases")
            )
            fig.update_layout(height=500)
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Stacked bar chart for top states
            top_10_states = state_totals.head(10).index
            top_states_data = filtered_data[filtered_data['State'].isin(top_10_states)]
            
            fig = px.bar(
                top_states_data,
                x='State',
                y=selected_crimes,
                title="Crime Types by Top 10 States",
                barmode='stack'
            )
            fig.update_layout(height=500, xaxis_tickangle=-45)
            st.plotly_chart(fig, use_container_width=True)
    
    # Geographic statistics
    st.subheader("📊 Geographic Statistics")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # State-wise statistics table
        st.subheader("🏛️ State-wise Statistics")
        state_stats = filtered_data.groupby('State').agg({
            'Total Crimes': ['sum', 'mean', 'std', 'min', 'max']
        }).round(2)
        state_stats.columns = ['Total', 'Average', 'Std Dev', 'Min', 'Max']
        state_stats = state_stats.sort_values('Total', ascending=False)
        st.dataframe(state_stats.head(15), use_container_width=True)
    
    with col2:
        # Regional statistics table
        st.subheader("🌍 Regional Statistics")
        regional_stats = filtered_data.groupby('Region').agg({
            'Total Crimes': ['sum', 'mean', 'std', 'min', 'max']
        }).round(2)
        regional_stats.columns = ['Total', 'Average', 'Std Dev', 'Min', 'Max']
        regional_stats = regional_stats.sort_values('Total', ascending=False)
        st.dataframe(regional_stats, use_container_width=True)
    
    # Advanced geographical visualizations
    st.subheader("🗺️ Advanced Geographical Visualizations")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Bubble chart for state comparison
        state_summary = filtered_data.groupby('State').agg({
            'Total Crimes': 'sum',
            'Year': 'count'
        }).reset_index()
        state_summary.columns = ['State', 'Total Crimes', 'Data Points']
        
        fig = px.scatter(
            state_summary,
            x='Data Points',
            y='Total Crimes',
            size='Total Crimes',
            color='Total Crimes',
            hover_name='State',
            title="State-wise Crime Analysis (Bubble Chart)",
            labels={'x': 'Data Points', 'y': 'Total Crimes'}
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Treemap for state hierarchy
        fig = px.treemap(
            state_summary,
            path=['State'],
            values='Total Crimes',
            title="State-wise Crime Distribution (Treemap)"
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    # Geographic insights
    st.markdown("---")
    st.subheader("💡 Geographic Insights")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.info("""
        **🗺️ Key Geographic Findings:**
        - Crime patterns vary significantly by region
        - Certain states show consistent high crime rates
        - Regional clustering of crime types
        - Urban vs rural crime distribution patterns
        """)
    
    with col2:
        st.success("""
        **📈 Geographic Analysis Features:**
        - State-wise crime mapping
        - Regional comparison analysis
        - Crime type geographic distribution
        - Interactive geographic filters
        """)
    
    # Data export
    st.markdown("---")
    st.subheader("📤 Geographic Data Export")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Export filtered data
        csv_filtered = filtered_data.to_csv(index=False)
        st.download_button(
            label="Download Filtered Geographic Data as CSV",
            data=csv_filtered,
            file_name="geographic_crime_data.csv",
            mime="text/csv"
        )
    
    with col2:
        # Export state statistics
        csv_stats = state_stats.to_csv()
        st.download_button(
            label="Download State Statistics as CSV",
            data=csv_stats,
            file_name="state_crime_statistics.csv",
            mime="text/csv"
        )
    
    st.markdown("---")
    
    # Footer
    st.markdown("""
    <div style='text-align: center; color: #666; padding: 20px;'>
        <p>🗺️ Geographic Crime Analysis Dashboard | Spatial crime pattern insights</p>
        <p>Comprehensive geographical analysis for understanding crime distribution</p>
    </div>
    """, unsafe_allow_html=True) 