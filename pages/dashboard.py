import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="Crop Dashboard",
    page_icon="📊",
    layout="wide"
)

def create_sample_data():
    # Fixed: Use 'ME' instead of 'M' and ensure all arrays have same length
    dates = pd.date_range(start='2024-01-01', end='2024-06-01', freq='ME')  # Changed 'M' to 'ME'
    n_dates = len(dates)
    
    return pd.DataFrame({
        'date': dates,
        'ndvi': np.random.uniform(0.3, 0.9, n_dates),
        'ndwi': np.random.uniform(0.1, 0.7, n_dates),
        'evi': np.random.uniform(0.2, 0.8, n_dates),
        'crop_health': np.random.choice(['Excellent', 'Good', 'Fair', 'Poor'], n_dates),
        'field_id': np.random.choice(['Field_A', 'Field_B', 'Field_C'], n_dates),
        'temperature': np.random.uniform(20, 35, n_dates),
        'rainfall': np.random.uniform(0, 50, n_dates)
    })

def main():
    st.title("📊 Crop Health Dashboard")
    st.markdown("### Real-time Monitoring & Analytics")
    
    try:
        # Create sample data
        df = create_sample_data()
        
        # Key metrics
        st.markdown("### 📈 Key Performance Indicators")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            avg_ndvi = df['ndvi'].mean()
            st.metric(
                label="Average NDVI", 
                value=f"{avg_ndvi:.2f}",
                delta="+0.02" if avg_ndvi > 0.6 else "-0.01"
            )
        
        with col2:
            avg_ndwi = df['ndwi'].mean()
            st.metric(
                label="Average NDWI", 
                value=f"{avg_ndwi:.2f}",
                delta="+0.03" if avg_ndwi > 0.4 else "-0.02"
            )
        
        with col3:
            health_counts = df['crop_health'].value_counts()
            excellent_pct = (health_counts.get('Excellent', 0) / len(df)) * 100
            st.metric(
                label="Crop Health Score", 
                value=f"{excellent_pct:.1f}%",
                delta="+5%" if excellent_pct > 60 else "-2%"
            )
        
        with col4:
            total_fields = df['field_id'].nunique()
            st.metric(
                label="Active Fields", 
                value=total_fields,
                delta="+1" if total_fields > 2 else "0"
            )
        
        # Time series charts
        st.markdown("### 📅 Vegetation Index Trends")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # NDVI Trend
            fig_ndvi = px.line(
                df, x='date', y='ndvi', 
                title='NDVI Trend Over Time',
                labels={'ndvi': 'NDVI Value', 'date': 'Date'}
            )
            fig_ndvi.update_layout(height=400)
            st.plotly_chart(fig_ndvi, use_container_width=True)
        
        with col2:
            # Multi-index comparison
            fig_comparison = go.Figure()
            fig_comparison.add_trace(go.Scatter(x=df['date'], y=df['ndvi'], mode='lines', name='NDVI', line=dict(color='green')))
            fig_comparison.add_trace(go.Scatter(x=df['date'], y=df['ndwi'], mode='lines', name='NDWI', line=dict(color='blue')))
            fig_comparison.add_trace(go.Scatter(x=df['date'], y=df['evi'], mode='lines', name='EVI', line=dict(color='orange')))
            fig_comparison.update_layout(
                title='Vegetation Indices Comparison',
                height=400,
                xaxis_title='Date',
                yaxis_title='Index Value'
            )
            st.plotly_chart(fig_comparison, use_container_width=True)
        
        # Field-wise analysis
        st.markdown("### 🌾 Field-wise Analysis")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Field performance
            field_avg = df.groupby('field_id')[['ndvi', 'ndwi', 'evi']].mean().reset_index()
            fig_field = px.bar(
                field_avg, x='field_id', y=['ndvi', 'ndwi', 'evi'],
                title='Average Indices by Field',
                barmode='group'
            )
            fig_field.update_layout(height=400)
            st.plotly_chart(fig_field, use_container_width=True)
        
        with col2:
            # Health status distribution
            health_dist = df['crop_health'].value_counts()
            fig_health = px.pie(
                values=health_dist.values,
                names=health_dist.index,
                title='Crop Health Distribution'
            )
            fig_health.update_layout(height=400)
            st.plotly_chart(fig_health, use_container_width=True)
        
        # Raw data
        st.markdown("### 📋 Raw Data")
        st.dataframe(df, use_container_width=True)
        
    except Exception as e:
        st.error(f"Error loading dashboard data: {str(e)}")
        st.info("Please check the data format and try again.")

if __name__ == "__main__":
    main()