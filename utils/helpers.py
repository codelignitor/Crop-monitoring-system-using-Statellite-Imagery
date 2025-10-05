import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def init_session_state():
    """Initialize session state variables"""
    if 'current_analysis' not in st.session_state:
        st.session_state.current_analysis = None
    
    if 'analysis_history' not in st.session_state:
        st.session_state.analysis_history = []
    
    if 'uploaded_files' not in st.session_state:
        st.session_state.uploaded_files = []

def format_file_size(size_bytes):
    """Format file size in human readable format"""
    if size_bytes == 0:
        return "0B"
    
    size_names = ["B", "KB", "MB", "GB"]
    i = 0
    while size_bytes >= 1024 and i < len(size_names)-1:
        size_bytes /= 1024.0
        i += 1
    
    return f"{size_bytes:.2f} {size_names[i]}"

def validate_image_file(file):
    """Validate uploaded image file"""
    valid_types = ['image/tiff', 'image/tif', 'image/png', 'image/jpeg']
    
    if file.type not in valid_types:
        return False, f"Unsupported file type: {file.type}"
    
    if file.size > 100 * 1024 * 1024:  # 100MB limit
        return False, "File size too large. Maximum 100MB allowed."
    
    return True, "File is valid"

def generate_sample_data(days=30):
    """Generate sample time series data for demonstration"""
    dates = [datetime.now() - timedelta(days=x) for x in range(days, 0, -1)]
    
    data = {
        'date': dates,
        'ndvi': np.random.normal(0.6, 0.1, days),
        'ndwi': np.random.normal(0.3, 0.08, days),
        'evi': np.random.normal(0.55, 0.09, days),
        'temperature': np.random.normal(25, 3, days),
        'precipitation': np.random.exponential(2, days)
    }
    
    return pd.DataFrame(data)

def calculate_health_score(ndvi, ndwi, evi):
    """Calculate overall health score from indices"""
    # Normalize each index to 0-1 scale
    ndvi_score = max(0, min(1, (ndvi + 1) / 2))  # NDVI ranges from -1 to 1
    ndwi_score = max(0, min(1, (ndwi + 1) / 2))  # NDWI ranges from -1 to 1
    evi_score = max(0, min(1, evi))  # EVI typically 0-1
    
    # Weighted average (NDVI given more importance)
    overall_score = (ndvi_score * 0.5 + ndwi_score * 0.3 + evi_score * 0.2) * 100
    
    return round(overall_score, 1)