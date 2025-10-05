import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import numpy as np
import pandas as pd
from utils.visualization import create_index_heatmap, create_comparison_charts

st.set_page_config(
    page_title="Analysis - Crop Monitoring",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Vegetation Analysis")
st.markdown("### Detailed analysis of crop health indices")

def create_sample_analysis():
    """Create sample analysis data for demonstration"""
    return {
        'ndvi': np.random.uniform(0.2, 0.8, (20, 20)).tolist(),
        'ndwi': np.random.uniform(-0.1, 0.5, (20, 20)).tolist(),
        'evi': np.random.uniform(0.1, 0.7, (20, 20)).tolist(),
        'avg_ndvi': 0.65,
        'avg_ndwi': 0.32,
        'avg_evi': 0.58,
        'image_path': 'synthetic_image.tif'
    }

def interpret_ndvi(value):
    """Interpret NDVI values"""
    if value < 0.2:
        return "Barren land or water", "🔴", "Poor"
    elif 0.2 <= value < 0.5:
        return "Sparse vegetation", "🟡", "Moderate"
    elif 0.5 <= value < 0.7:
        return "Healthy vegetation", "🟢", "Good"
    else:
        return "Dense healthy vegetation", "🔵", "Excellent"

def interpret_ndwi(value):
    """Interpret NDWI values"""
    if value < 0:
        return "Stressed vegetation or bare soil", "🔴", "Poor"
    else:
        return "Healthy vegetation with adequate moisture", "🟢", "Good"

def interpret_evi(value):
    """Interpret EVI values"""
    if value < 0.2:
        return "Stressed or sparse vegetation", "🔴", "Poor"
    else:
        return "Healthy vegetation", "🟢", "Good"

def main():
    # Check if we have analysis data
    if 'current_analysis' not in st.session_state:
        st.warning("No analysis data available. Please upload an image first.")
        
        if st.button("Load Sample Analysis for Demonstration"):
            st.session_state.current_analysis = create_sample_analysis()
            st.rerun()
        return
    
    analysis = st.session_state.current_analysis
    
    # Convert lists to numpy arrays for processing
    ndvi_array = np.array(analysis['ndvi'])
    ndwi_array = np.array(analysis['ndwi'])
    evi_array = np.array(analysis['evi'])
    
    # Key Metrics at the top
    st.markdown("### 📊 Summary Metrics")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        ndvi_interpretation, ndvi_emoji, ndvi_status = interpret_ndvi(analysis['avg_ndvi'])
        st.metric(
            "NDVI - Normalized Difference Vegetation Index",
            f"{analysis['avg_ndvi']:.3f}",
            ndvi_status,
            help=f"Measures vegetation health. {ndvi_interpretation}"
        )
        st.caption(f"{ndvi_emoji} {ndvi_interpretation}")
    
    with col2:
        ndwi_interpretation, ndwi_emoji, ndwi_status = interpret_ndwi(analysis['avg_ndwi'])
        st.metric(
            "NDWI - Normalized Difference Water Index", 
            f"{analysis['avg_ndwi']:.3f}",
            ndwi_status,
            help=f"Measures water content. {ndwi_interpretation}"
        )
        st.caption(f"{ndwi_emoji} {ndwi_interpretation}")
    
    with col3:
        evi_interpretation, evi_emoji, evi_status = interpret_evi(analysis['avg_evi'])
        st.metric(
            "EVI - Enhanced Vegetation Index",
            f"{analysis['avg_evi']:.3f}",
            evi_status,
            help=f"Enhanced vegetation measurement. {evi_interpretation}"
        )
        st.caption(f"{evi_emoji} {evi_interpretation}")
    
    # Visualization Section
    st.markdown("### 🗺️ Spatial Analysis")
    
    # Heatmaps
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### NDVI Heatmap")
        fig_ndvi = px.imshow(
            ndvi_array,
            title="NDVI Distribution",
            color_continuous_scale="RdYlGn",
            aspect="auto"
        )
        fig_ndvi.update_layout(height=400)
        st.plotly_chart(fig_ndvi, use_container_width=True)
    
    with col2:
        st.markdown("#### NDWI Heatmap")
        fig_ndwi = px.imshow(
            ndwi_array,
            title="NDWI Distribution", 
            color_continuous_scale="Blues",
            aspect="auto"
        )
        fig_ndwi.update_layout(height=400)
        st.plotly_chart(fig_ndwi, use_container_width=True)
    
    # Statistical Analysis
    st.markdown("### 📈 Statistical Analysis")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("#### NDVI Statistics")
        ndvi_stats = {
            "Mean": f"{ndvi_array.mean():.3f}",
            "Std Dev": f"{ndvi_array.std():.3f}",
            "Min": f"{ndvi_array.min():.3f}",
            "Max": f"{ndvi_array.max():.3f}",
            "Healthy Pixels": f"{(ndvi_array > 0.5).sum()}/{ndvi_array.size}"
        }
        for key, value in ndvi_stats.items():
            st.metric(key, value)
    
    with col2:
        st.markdown("#### NDWI Statistics")
        ndwi_stats = {
            "Mean": f"{ndwi_array.mean():.3f}",
            "Std Dev": f"{ndwi_array.std():.3f}",
            "Min": f"{ndwi_array.min():.3f}",
            "Max": f"{ndwi_array.max():.3f}",
            "Healthy Pixels": f"{(ndwi_array > 0).sum()}/{ndwi_array.size}"
        }
        for key, value in ndwi_stats.items():
            st.metric(key, value)
    
    with col3:
        st.markdown("#### EVI Statistics")
        evi_stats = {
            "Mean": f"{evi_array.mean():.3f}",
            "Std Dev": f"{evi_array.std():.3f}",
            "Min": f"{evi_array.min():.3f}",
            "Max": f"{evi_array.max():.3f}",
            "Healthy Pixels": f"{(evi_array > 0.2).sum()}/{evi_array.size}"
        }
        for key, value in evi_stats.items():
            st.metric(key, value)
    
    # Distribution Charts
    st.markdown("### 📊 Distribution Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # NDVI distribution
        fig_hist = go.Figure()
        fig_hist.add_trace(go.Histogram(x=ndvi_array.flatten(), name="NDVI", nbinsx=20))
        fig_hist.update_layout(
            title="NDVI Value Distribution",
            xaxis_title="NDVI Value",
            yaxis_title="Frequency",
            height=300
        )
        st.plotly_chart(fig_hist, use_container_width=True)
    
    with col2:
        # All indices comparison
        fig_box = go.Figure()
        fig_box.add_trace(go.Box(y=ndvi_array.flatten(), name="NDVI"))
        fig_box.add_trace(go.Box(y=ndwi_array.flatten(), name="NDWI"))
        fig_box.add_trace(go.Box(y=evi_array.flatten(), name="EVI"))
        fig_box.update_layout(
            title="Vegetation Indices Comparison",
            yaxis_title="Index Value",
            height=300
        )
        st.plotly_chart(fig_box, use_container_width=True)
    
    # Health Assessment
    st.markdown("### 🏥 Crop Health Assessment")
    
    # Calculate health percentages
    ndvi_healthy_pct = (ndvi_array > 0.5).sum() / ndvi_array.size * 100
    ndwi_healthy_pct = (ndwi_array > 0).sum() / ndwi_array.size * 100
    evi_healthy_pct = (evi_array > 0.2).sum() / evi_array.size * 100
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("NDVI Health Score", f"{ndvi_healthy_pct:.1f}%")
        st.progress(ndvi_healthy_pct / 100)
    
    with col2:
        st.metric("NDWI Health Score", f"{ndwi_healthy_pct:.1f}%")
        st.progress(ndwi_healthy_pct / 100)
    
    with col3:
        st.metric("EVI Health Score", f"{evi_healthy_pct:.1f}%")
        st.progress(evi_healthy_pct / 100)
    
    # Recommendations
    st.markdown("### 💡 Recommendations")
    
    recommendations = []
    
    if analysis['avg_ndvi'] < 0.5:
        recommendations.append("Consider increasing fertilizer application for sparse vegetation areas")
    if analysis['avg_ndwi'] < 0:
        recommendations.append("Implement irrigation in areas showing water stress")
    if analysis['avg_evi'] < 0.2:
        recommendations.append("Monitor for pest activity and consider soil testing")
    
    if not recommendations:
        recommendations.append("Crops are in good condition. Continue current management practices.")
    
    for i, rec in enumerate(recommendations, 1):
        st.write(f"{i}. {rec}")
    
    # Navigation to reports
    st.markdown("---")
    st.info("Ready to generate a comprehensive report? Visit the **Reports** page to download your analysis findings.")

if __name__ == "__main__":
    main()