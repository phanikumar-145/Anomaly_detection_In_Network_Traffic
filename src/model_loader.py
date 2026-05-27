"""
Model Loading for Network Intrusion Detection System
"""

import joblib
from pathlib import Path
import streamlit as st


@st.cache_resource
def load_model():
    """Load trained Random Forest model"""
    try:
        model = joblib.load('best_model.pkl')
        return model
    except Exception as e:
        st.error(f"Error loading model: {e}")
        return None


@st.cache_data
def load_processed_data():
    """Load preprocessed data"""
    try:
        data = joblib.load('processed_data.pkl')
        return data
    except Exception as e:
        st.error(f"Error loading data: {e}")
        return None
