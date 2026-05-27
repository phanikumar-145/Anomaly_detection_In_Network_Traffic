"""
Network Intrusion Detection System - Streamlit Application
Advanced ML-Powered Network Security with Real-Time Threat Detection
"""

import streamlit as st
import warnings
warnings.filterwarnings('ignore')

# Import from src modules
from src.styles import CUSTOM_CSS
from src.model_loader import load_model, load_processed_data
from src.ui_components import render_header, render_sidebar
from src.pages import (
    render_home_page,
    render_dataset_page,
    render_preprocessing_page,
    render_single_analysis_page,
    render_analytics_page
)

# ==============================================================================
# PAGE CONFIGURATION
# ==============================================================================

st.set_page_config(
    page_title="Network Intrusion Detection AI",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==============================================================================
# MAIN APP
# ==============================================================================

def main():
    """Main application"""
    # Apply styles
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
    
    # Initialize session state
    if 'page' not in st.session_state:
        st.session_state.page = 'home'
    
    if 'model' not in st.session_state:
        st.session_state.model = None
    
    if 'data' not in st.session_state:
        st.session_state.data = None
    
    if 'prediction_history' not in st.session_state:
        st.session_state.prediction_history = []
    
    # Load model and data on startup
    if st.session_state.model is None:
        with st.spinner("🔄 Loading model..."):
            model = load_model()
            if model is not None:
                st.session_state.model = model
    
    if st.session_state.data is None:
        with st.spinner("🔄 Loading data..."):
            data = load_processed_data()
            if data is not None:
                st.session_state.data = data
    
    # Render UI
    render_header()
    render_sidebar()
    # Route to pages
    if st.session_state.page == 'home':
        render_home_page()
    elif st.session_state.page == 'dataset':
        render_dataset_page()
    elif st.session_state.page == 'preprocessing':
        render_preprocessing_page()
    elif st.session_state.page == 'single':
        render_single_analysis_page()
    elif st.session_state.page == 'analytics':
        render_analytics_page()

if __name__ == "__main__":
    main()
