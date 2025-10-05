import streamlit as st



# Page configuration
st.set_page_config(
    page_title="Crop Monitoring System",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS with improved card backgrounds
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #2E8B57;
        text-align: center;
        margin-bottom: 2rem;
        font-weight: bold;
    }
    
    .feature-card {
        background: linear-gradient(135deg, #1e3c32 0%, #2d5a4a 100%);
        padding: 1.5rem;
        border-radius: 15px;
        border-left: 5px solid #4CAF50;
        margin: 1rem 0;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        color: white;
        transition: transform 0.3s ease;
    }
    
    .feature-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 12px rgba(0, 0, 0, 0.15);
    }
    
    .feature-card h3, .feature-card h4 {
        color: #ffffff;
        margin-top: 0;
        font-weight: 600;
    }
    
    .feature-card p {
        color: #e8f5e8;
        line-height: 1.6;
        margin-bottom: 0;
    }
    
    .welcome-card {
        background: linear-gradient(135deg, #2E8B57 0%, #3DA56A 100%);
        padding: 2rem;
        border-radius: 15px;
        color: white;
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
    }
    
    .welcome-card h3 {
        color: #ffffff;
        font-weight: 600;
    }
    
    .welcome-card p {
        color: #f0fff0;
        font-size: 1.1rem;
        line-height: 1.6;
    }
    
    .info-box {
        background: linear-gradient(135deg, #1976D2 0%, #42A5F5 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 5px solid #2196F3;
    }
    
    .section-header {
        color: #2E8B57;
        font-weight: 600;
        margin: 2rem 0 1rem 0;
        border-bottom: 2px solid #2E8B57;
        padding-bottom: 0.5rem;
    }
</style>
""", unsafe_allow_html=True)

def main():
    st.markdown('<h1 class="main-header">🌱 Crop Monitoring System</h1>', unsafe_allow_html=True)
    st.markdown("### Satellite Image Analysis for Crop Health Management")
    
    # Welcome section
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("""
        <div class="welcome-card">
        <h3>🚀 Welcome to Your Crop Monitoring Dashboard</h3>
        <p>This intelligent system helps you monitor crop health using advanced satellite imagery analysis. 
        Get real-time insights into vegetation health, water stress, and overall crop performance.</p>
        </div>
        """, unsafe_allow_html=True)
    
    # with col2:
        # st.image("https://cdn-icons-png.flaticon.com/512/2972/2972426.png", width=150)
    
    # Features grid
    st.markdown('<h3 class="section-header">📋 Key Features</h3>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="feature-card">
        <h4>🖼️ Image Upload</h4>
        <p>Upload multispectral satellite images in GeoTIFF format for comprehensive analysis and processing</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="feature-card">
        <h4>📄 Smart Reports</h4>
        <p>Generate comprehensive crop health reports with actionable recommendations and insights</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="feature-card">
        <h4>📈 Vegetation Analysis</h4>
        <p>Calculate NDVI, NDWI, and EVI indices for precise crop health assessment and monitoring</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="feature-card">
        <h4>🌍 Real-time Monitoring</h4>
        <p>Monitor multiple fields simultaneously and track changes over different time periods</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="feature-card">
        <h4>📊 Interactive Dashboard</h4>
        <p>Visualize results with interactive charts, heatmaps, and detailed analytics</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="feature-card">
        <h4>🔍 Synthetic Data</h4>
        <p>Test the system with automatically generated sample data for demonstration purposes</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Quick start guide
    st.markdown('<h3 class="section-header">🚀 Getting Started</h3>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="info-box">
    <h4>Quick Start Guide</h4>
    <ol style="color: white; margin-bottom: 0;">
        <li><strong>Navigate to Upload Image</strong> - Upload your satellite imagery in supported formats</li>
        <li><strong>View Analysis</strong> - See detailed vegetation index calculations and metrics</li>
        <li><strong>Check Dashboard</strong> - Monitor overall crop health metrics and trends</li>
        <li><strong>Generate Reports</strong> - Download comprehensive analysis reports with insights</li>
    </ol>
    </div>
    """, unsafe_allow_html=True)
    
    # System status
    st.markdown('<h3 class="section-header">🔧 System Status</h3>', unsafe_allow_html=True)
    
    # Status indicators
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.success("✅ **Frontend**: Running")
        st.success("✅ **Image Processing**: Ready")
    
    with col2:
        st.success("✅ **Analysis Engine**: Active")
        st.success("✅ **Report Generator**: Available")
    
    with col3:
        # Check backend connection
        try:
            # Simulate backend connection check
            backend_connected = False  # Set to True if backend is available
            if backend_connected:
                st.success("✅ **Backend API**: Connected")
            else:
                st.warning("⚠️ **Backend API**: Demo Mode")
        except Exception as e:
            st.warning("⚠️ **Backend API**: Demo Mode")

if __name__ == "__main__":
    main()