"""
UI Components for Network Intrusion Detection System
"""

import streamlit as st


def render_header():
    """Render application header"""
    st.markdown("""
        <div class="main-header">
            <h1>Network Intrusion Detection AI System</h1>
        </div>
    """, unsafe_allow_html=True)


def render_sidebar():
    """Render sidebar navigation"""
    with st.sidebar:
        st.markdown("""
            <div style="text-align: center; padding: 1rem; color: white;">
                <h1 style="font-size: 3rem; margin: 0;">🛡️</h1>
                <h3 style="margin: 0.5rem 0; color: white;">Network Security AI</h3>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        st.markdown("### Navigation")
        
        if st.button("Problem Statement", key="nav_home", use_container_width=True):
            st.session_state.page = 'home'
            st.rerun()
        
        if st.button("Dataset Information", key="nav_dataset", use_container_width=True):
            st.session_state.page = 'dataset'
            st.rerun()
        
        if st.button("Dataset Preprocessing", key="nav_preprocessing", use_container_width=True):
            st.session_state.page = 'preprocessing'
            st.rerun()
        
        if st.button("Model Training", key="nav_analytics", use_container_width=True):
            st.session_state.page = 'analytics'
            st.rerun()
        
        if st.button("Packet Analysis", key="nav_single", use_container_width=True):
            st.session_state.page = 'single'
            st.rerun()
        
        st.markdown("---")
        
        st.markdown("### System Status")
        
        if st.session_state.model is not None:
            st.success("✅ Model Loaded")
            st.metric("Model Type", "Random Forest")
            st.metric("Accuracy", "99.58%")
        else:
            st.error("❌ Model Not Loaded")
        
        st.markdown("---")
        
        st.markdown("### Quick Stats")
        if st.session_state.data:
            col1, col2 = st.columns(2)
            with col1:
                st.metric("Features", "29")
                st.metric("Training", "94,280")
            with col2:
                st.metric("Test", "37,792")
                st.metric("Detections", len(st.session_state.prediction_history))
