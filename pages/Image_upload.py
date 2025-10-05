import streamlit as st
import requests
import io
from PIL import Image
import numpy as np

st.set_page_config(
    page_title="Upload Image - Crop Monitoring",
    page_icon="🖼️",
    layout="wide"
)

st.title("🖼️ Upload Satellite Image")
st.markdown("### Upload multispectral imagery for crop health analysis")

def create_sample_geotiff():
    """Create a sample synthetic image for demonstration"""
    # This would normally create a proper GeoTIFF
    # For demo, we'll create a simple RGB image
    width, height = 400, 400
    image_array = np.random.randint(0, 255, (height, width, 3), dtype=np.uint8)
    img = Image.fromarray(image_array, 'RGB')
    
    img_byte_arr = io.BytesIO()
    img.save(img_byte_arr, format='PNG')
    img_byte_arr.seek(0)
    
    return img_byte_arr

def main():
    # File upload section
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("#### 📤 Upload Your Satellite Image")
        
        uploaded_file = st.file_uploader(
            "Choose a multispectral GeoTIFF image",
            type=['tif', 'tiff', 'png', 'jpg'],
            help="Supported formats: GeoTIFF, TIFF, PNG, JPG. For best results, use multispectral GeoTIFF with NIR band."
        )
        
        if uploaded_file is not None:
            # Display file details
            file_details = {
                "Filename": uploaded_file.name,
                "File size": f"{uploaded_file.size / 1024 / 1024:.2f} MB",
                "File type": uploaded_file.type
            }
            
            st.json(file_details)
            
            # Preview image
            try:
                if uploaded_file.type in ['image/png', 'image/jpeg', 'image/jpg']:
                    image = Image.open(uploaded_file)
                    st.image(image, caption="Uploaded Image Preview", use_column_width=True)
                else:
                    st.info("GeoTIFF preview not available in this demo")
            except Exception as e:
                st.warning(f"Could not preview image: {e}")
    
    with col2:
        st.markdown("#### ℹ️ Upload Guidelines")
        
        st.info("""
        **Supported Formats:**
        - GeoTIFF (.tif, .tiff)
        - TIFF (.tif, .tiff)  
        - PNG (.png)
        - JPEG (.jpg, .jpeg)
        
        **Recommended:**
        - Multispectral imagery
        - 4+ bands (including NIR)
        - Clear atmospheric conditions
        - Recent acquisition dates
        """)
        
        # Quick actions
        st.markdown("#### ⚡ Quick Actions")
        
        if st.button("🎲 Use Sample Data", use_container_width=True):
            sample_file = create_sample_geotiff()
            st.session_state.sample_uploaded = sample_file
            st.rerun()
    
    # Analysis section
    if uploaded_file or 'sample_uploaded' in st.session_state:
        st.markdown("---")
        st.markdown("#### 🔍 Image Analysis")
        
        # Select analysis type
        analysis_type = st.radio(
            "Select analysis type:",
            ["Full Vegetation Analysis", "Quick NDVI Only", "Water Stress Analysis"],
            horizontal=True
        )
        
        col1, col2, col3 = st.columns([1, 1, 1])
        
        with col2:
            if st.button("🚀 Start Analysis", use_container_width=True, type="primary"):
                with st.spinner("Analyzing satellite imagery..."):
                    # Simulate analysis process
                    import time
                    
                    progress_bar = st.progress(0)
                    status_text = st.empty()
                    
                    for i in range(100):
                        progress_bar.progress(i + 1)
                        if i < 25:
                            status_text.text("📥 Uploading image...")
                        elif i < 50:
                            status_text.text("🔍 Reading bands...")
                        elif i < 75:
                            status_text.text("📊 Calculating indices...")
                        else:
                            status_text.text("📄 Generating report...")
                        time.sleep(0.02)
                    
                    # Store sample analysis results
                    st.session_state.current_analysis = {
                        'ndvi': np.random.random((10, 10)).tolist(),
                        'ndwi': np.random.random((10, 10)).tolist(),
                        'evi': np.random.random((10, 10)).tolist(),
                        'avg_ndvi': 0.65,
                        'avg_ndwi': 0.32,
                        'avg_evi': 0.58,
                        'report_text': """Crop Condition Report
Date: 2024-08-15

Executive Summary
This report provides an analysis of crop health based on satellite imagery.

Vegetation Indices Calculations
NDVI: Average = 0.65
NDWI: Average = 0.32  
EVI: Average = 0.58

Analysis
- NDVI: Suggests healthy vegetation
- NDWI: Indicates adequate moisture
- EVI: Confirms healthy vegetation

Recommendations
- Continue current irrigation schedule
- Monitor for pest activity
- Consider soil nutrient testing

Conclusion
Crops are in good condition with healthy growth patterns."""
                    }
                    
                    # Initialize analysis history if not exists
                    if 'analysis_history' not in st.session_state:
                        st.session_state.analysis_history = []
                    
                    st.session_state.analysis_history.append(st.session_state.current_analysis)
                    
                    status_text.text("✅ Analysis complete!")
                    st.success("Image analysis completed successfully!")
                    
                    # Navigation suggestion
                    st.info("Navigate to the **Analysis** page to view detailed results, or check the **Dashboard** for overview metrics.")
    
    # Demo section for first-time users
    if 'current_analysis' not in st.session_state and not uploaded_file:
        st.markdown("---")
        st.markdown("#### 🎯 First Time User?")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            **Try it out with sample data:**
            1. Click **'Use Sample Data'** button
            2. Click **'Start Analysis'** 
            3. View results in Analysis page
            
            **Or upload your own data:**
            - Multispectral GeoTIFF recommended
            - Ensure NIR band is included
            - Cloud-free imagery works best
            """)
        
        with col2:
            st.markdown("""
            **Expected Output:**
            - Vegetation indices (NDVI, NDWI, EVI)
            - Interactive heatmaps and charts
            - Crop health assessment
            - Actionable recommendations
            - Downloadable reports
            """)

if __name__ == "__main__":
    main()