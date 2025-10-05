import requests
import streamlit as st
import json

# Backend API configuration
API_BASE_URL = "http://localhost:8000"  #  Django backend URL

def check_backend_connection():
    """Check if the Django backend is accessible"""
    try:
        response = requests.get(f"{API_BASE_URL}/admin/", timeout=5)
        return response.status_code == 200
    except:
        return False

def upload_image(image_file):
    """Upload image to Django backend"""
    try:
        files = {'image': image_file}
        response = requests.post(f"{API_BASE_URL}/upload-image/", files=files)
        
        if response.status_code == 200:
            return response.json()
        else:
            st.error(f"Upload failed: {response.text}")
            return None
    except Exception as e:
        st.error(f"Upload error: {str(e)}")
        return None

def get_analysis(image_id):
    """Get vegetation indices analysis for an image"""
    try:
        response = requests.get(f"{API_BASE_URL}/calculate-indices/{image_id}/")
        
        if response.status_code == 200:
            return response.json()
        else:
            st.error(f"Analysis failed: {response.text}")
            return None
    except Exception as e:
        st.error(f"Analysis error: {str(e)}")
        return None

def get_image_list():
    """Get list of uploaded images"""
    try:
        response = requests.get(f"{API_BASE_URL}/images/")
        if response.status_code == 200:
            return response.json()
        return []
    except:
        return []

# Demo functions for when backend is not available
def demo_upload_image(image_file):
    """Demo function for image upload"""
    return {"id": 1, "message": "Image uploaded successfully (demo)"}

def demo_get_analysis(image_id):
    """Demo function for analysis"""
    import numpy as np
    return {
        "ndvi": np.random.uniform(0.2, 0.8, (10, 10)).tolist(),
        "ndwi": np.random.uniform(-0.1, 0.5, (10, 10)).tolist(),
        "evi": np.random.uniform(0.1, 0.7, (10, 10)).tolist(),
        "avg_ndvi": 0.65,
        "avg_ndwi": 0.32,
        "avg_evi": 0.58,
        "message": "Analysis complete (demo data)"
    }