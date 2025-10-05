import plotly.express as px
import plotly.graph_objects as go
import numpy as np
import pandas as pd
from PIL import Image
import streamlit as st

def create_index_heatmap(index_data, title="Vegetation Index"):
    """Create a heatmap for vegetation indices"""
    fig = px.imshow(
        index_data,
        title=title,
        aspect='auto',
        color_continuous_scale='Viridis'
    )
    fig.update_layout(
        coloraxis_colorbar=dict(title="Index Value"),
        height=400
    )
    return fig

def create_comparison_charts(ndvi_data, ndwi_data, evi_data, dates=None):
    """Create comparison charts for different vegetation indices"""
    
    if dates is None:
        dates = list(range(len(ndvi_data)))
    
    # Create a simple line chart comparing indices
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=dates, y=ndvi_data,
        mode='lines',
        name='NDVI',
        line=dict(color='green', width=3)
    ))
    
    fig.add_trace(go.Scatter(
        x=dates, y=ndwi_data,
        mode='lines',
        name='NDWI',
        line=dict(color='blue', width=3)
    ))
    
    fig.add_trace(go.Scatter(
        x=dates, y=evi_data,
        mode='lines',
        name='EVI',
        line=dict(color='orange', width=3)
    ))
    
    fig.update_layout(
        title='Vegetation Indices Comparison',
        xaxis_title='Time Period',
        yaxis_title='Index Value',
        height=400,
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    
    return fig

def create_statistical_summary(ndvi_data, ndwi_data, evi_data):
    """Create a statistical summary of vegetation indices"""
    stats_data = {
        'Index': ['NDVI', 'NDWI', 'EVI'],
        'Mean': [np.mean(ndvi_data), np.mean(ndwi_data), np.mean(evi_data)],
        'Std Dev': [np.std(ndvi_data), np.std(ndwi_data), np.std(evi_data)],
        'Min': [np.min(ndvi_data), np.min(ndwi_data), np.min(evi_data)],
        'Max': [np.max(ndvi_data), np.max(ndwi_data), np.max(evi_data)]
    }
    
    return stats_data

def create_health_status_chart(health_data):
    """Create a chart showing crop health status distribution"""
    unique, counts = np.unique(health_data, return_counts=True)
    
    fig = px.pie(
        values=counts,
        names=unique,
        title='Crop Health Status Distribution',
        color_discrete_sequence=px.colors.sequential.Viridis
    )
    
    fig.update_layout(height=400)
    return fig


def create_timeseries_plot(dates, values, title="Vegetation Index Over Time"):
    """Create a time series plot"""
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=dates,
        y=values,
        mode='lines+markers',
        name=title
    ))
    
    fig.update_layout(
        title=title,
        xaxis_title="Date",
        yaxis_title="Index Value",
        height=300
    )
    
    return fig

def create_health_gauge(value, title, ranges):
    """Create a gauge chart for health indicators"""
    fig = go.Figure(go.Indicator(
        mode = "gauge+number+delta",
        value = value,
        domain = {'x': [0, 1], 'y': [0, 1]},
        title = {'text': title},
        delta = {'reference': 0.5},
        gauge = {
            'axis': {'range': [None, 1]},
            'bar': {'color': "darkblue"},
            'steps': [
                {'range': [0, ranges[0]], 'color': "lightgray"},
                {'range': [ranges[0], ranges[1]], 'color': "yellow"},
                {'range': [ranges[1], 1], 'color': "lightgreen"}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': 0.9
            }
        }
    ))
    
    fig.update_layout(height=250)
    return fig