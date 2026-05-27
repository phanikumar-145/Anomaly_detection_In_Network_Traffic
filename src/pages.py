"""
Page Rendering Functions for Network Intrusion Detection System
"""

import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from PIL import Image
import time
import shap
import matplotlib.pyplot as plt
from sklearn.metrics import confusion_matrix


def render_home_page():
    """Render problem statement page with image"""
    st.title("Problem Statement")
    
    # Display network security image
    try:
        img = Image.open("Gemini_Generated_Image_cabwugcabwugcabw.png")
        st.image(img, width=400)
    except:
        pass
    
    st.markdown("""
    ### 🎯 **Problem Statement**  
    Network security threats are among the most critical challenges facing organizations in the digital age. 
    Cyberattacks such as DoS, DDoS, port scanning, and unauthorized access attempts pose severe risks to 
    data integrity, system availability, and organizational reputation. Traditional signature-based intrusion 
    detection systems struggle to identify novel attack patterns and generate high false-positive rates.

    🔹 **High Stakes** – Successful cyberattacks can lead to data breaches, financial losses, and system downtime.  
    🔹 **Real-Time Detection Required** – Network traffic must be analyzed in real-time to prevent attacks before damage occurs.  
    🔹 **Complex Attack Patterns** – Modern attacks use sophisticated techniques that evade traditional detection methods.  
    🔹 **High Volume Processing** – Networks generate massive amounts of traffic data requiring efficient analysis.  

    ---

    #### 🎯 **Project Objective**  
    This research aims to develop an **AI-powered Network Intrusion Detection System (NIDS)** that leverages 
    **machine learning algorithms** to accurately detect network attacks in real-time. The proposed approach includes:  

    ✅ **Random Forest Classification** – Ensemble learning method achieving **99.58% accuracy** in detecting network intrusions.  
    ✅ **PCA Dimensionality Reduction** – Reduces 122 features to 29 principal components while retaining 95% variance.  
    ✅ **Advanced Preprocessing** – One-Hot Encoding, Min-Max Scaling, and SMOTE balancing for optimal model performance.  
    ✅ **Explainable AI with SHAP** – Provides transparent explanations for each detection decision.  
    ✅ **Real-Time Detection** – Capable of analyzing network packets in real-time with high accuracy.  

    This approach enhances the accuracy and reliability of network intrusion detection, enabling security teams 
    to **respond faster to threats** and protect critical infrastructure.  

    ---

    #### 🧠 **Machine Learning Model Used**  
    The proposed system incorporates advanced machine learning techniques:  

    🔹 **Random Forest Classifier** – Ensemble of 100 decision trees achieving **99.58% accuracy**.  
    🔹 **Feature Engineering** – PCA-based dimensionality reduction from 122 to 29 features.  
    🔹 **Data Balancing** – SMOTE oversampling to handle class imbalance in training data.  
    🔹 **Robust Scaling** – Min-Max normalization for consistent feature ranges.  

    ---

    #### 🌐 **Real-World Applications & End Users**  
    🔹 **Enterprise Networks** – Protect corporate networks from intrusions and data breaches.  
    🔹 **Cloud Service Providers** – Monitor and secure cloud infrastructure from attacks.  
    🔹 **Government & Military** – Safeguard critical infrastructure and sensitive information.  
    🔹 **Financial Institutions** – Detect and prevent fraudulent network activities.  
    🔹 **IoT Security** – Monitor Internet of Things devices for suspicious behavior.  

    🏆 **This research introduces a robust and accurate network intrusion detection system that enhances security 
    posture, reduces response time, and supports security teams in protecting digital assets.**
    """)


def render_dataset_page():
    """Render dataset information page with samples"""
    st.title("Dataset Information")
    
    st.markdown("""
    <div class="info-box">
        <h3>📊 KDD Cup 1999 Network Intrusion Detection Dataset</h3>
        <p>
            The KDD Cup 1999 dataset is a widely-used benchmark for evaluating network intrusion detection systems.
            It was created from network traffic data captured during a simulated military network environment.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("### 📈 Dataset Statistics")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
        <div class="metric-card">
            <h3>132,072</h3>
            <p>Total Samples</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="metric-card">
            <h3>94,280</h3>
            <p>Training Set</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="metric-card">
            <h3>37,792</h3>
            <p>Test Set</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
        <div class="metric-card">
            <h3>42</h3>
            <p>Original Features</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("### 🔍 Feature Categories")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        #### Basic Features (9)
        - **duration**: Connection duration
        - **protocol_type**: TCP, UDP, ICMP
        - **service**: HTTP, FTP, SMTP, etc.
        - **flag**: Connection status
        - **src_bytes**: Source to destination bytes
        - **dst_bytes**: Destination to source bytes
        - **land**: Same host/port connection
        - **wrong_fragment**: Wrong fragments
        - **urgent**: Urgent packets
        """)
        
        st.markdown("""
        #### Content Features (13)
        - **hot**: Hot indicators
        - **num_failed_logins**: Failed login attempts
        - **logged_in**: Login status
        - **num_compromised**: Compromised conditions
        - **root_shell**: Root shell access
        - **su_attempted**: Su root attempts
        - And more...
        """)
    
    with col2:
        st.markdown("""
        #### Traffic Features (9)
        - **count**: Connections to same host
        - **srv_count**: Connections to same service
        - **serror_rate**: SYN error rate
        - **srv_serror_rate**: Service SYN error rate
        - **rerror_rate**: REJ error rate
        - **srv_rerror_rate**: Service REJ error rate
        - **same_srv_rate**: Same service rate
        - **diff_srv_rate**: Different service rate
        - **srv_diff_host_rate**: Service different host rate
        """)
        
        st.markdown("""
        #### Host-Based Features (10)
        - **dst_host_count**: Destination host count
        - **dst_host_srv_count**: Destination host service count
        - **dst_host_same_srv_rate**: Same service rate
        - **dst_host_diff_srv_rate**: Different service rate
        - And more...
        """)
    
    st.markdown("### 📊 Class Distribution")
    
    if st.session_state.data:
        data = st.session_state.data
        y_train = data['y_train']
        y_test = data['y_test']
        
        if isinstance(y_train, pd.Series):
            y_train = y_train.values
        if isinstance(y_test, pd.Series):
            y_test = y_test.values
        
        train_normal = np.sum(y_train == 0)
        train_attack = np.sum(y_train == 1)
        test_normal = np.sum(y_test == 0)
        test_attack = np.sum(y_test == 1)
        
        fig = go.Figure()
        
        fig.add_trace(go.Bar(
            name='Normal',
            x=['Training Set', 'Test Set'],
            y=[train_normal, test_normal],
            marker_color='#00ff88'
        ))
        
        fig.add_trace(go.Bar(
            name='Attack',
            x=['Training Set', 'Test Set'],
            y=[train_attack, test_attack],
            marker_color='#ff3366'
        ))
        
        fig.update_layout(
            title="Class Distribution in Training and Test Sets",
            xaxis_title="Dataset",
            yaxis_title="Number of Samples",
            barmode='group',
            height=400,
            template='plotly_white'
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        st.markdown("### 📋 Sample Data (First 10 Samples from Test Set)")
        
        X_test = data['X_test'][:10]
        y_test_sample = y_test[:10]
        
        sample_df = pd.DataFrame(X_test[:, :5], columns=[f'PCA_{i+1}' for i in range(5)])
        sample_df['Label'] = ['Normal' if y == 0 else 'Attack' for y in y_test_sample]
        
        st.dataframe(sample_df, use_container_width=True)
    
    st.markdown("""
    ### 🎯 Attack Types in Dataset
    
    The dataset contains various types of network attacks:
    
    - **DoS (Denial of Service)**: back, land, neptune, pod, smurf, teardrop
    - **R2L (Remote to Local)**: ftp_write, guess_passwd, imap, multihop, phf, spy, warezclient, warezmaster
    - **U2R (User to Root)**: buffer_overflow, loadmodule, perl, rootkit
    - **Probe**: ipsweep, nmap, portsweep, satan
    """)


def render_preprocessing_page():
    """Render dataset preprocessing page"""
    st.title("Dataset Preprocessing")
    
    st.markdown("""
    <div class="info-box">
        <h3>🔧 Data Preprocessing Pipeline</h3>
        <p>
            The preprocessing pipeline transforms raw network traffic data into a format suitable for 
            machine learning. This includes encoding, scaling, dimensionality reduction, and balancing.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("### 📊 Original Data Sample")
    
    st.markdown("""
    **Raw KDD Cup Data Format:**
    ```
    0,tcp,http,SF,215,45076,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,1,1,0.00,0.00,0.00,0.00,1.00,0.00,0.00,0,0,0.00,0.00,0.00,0.00,0.00,0.00,0.00,0.00,normal
    ```
    
    This represents a single network connection with 41 features and a label (normal/attack).
    """)
    
    st.markdown("### 🔄 Preprocessing Steps")
    
    steps = [
        {
            "step": "1. Data Loading",
            "description": "Load KDD Cup dataset with 132,072 samples and 42 features",
            "details": "- Read CSV file with predefined column names\n- Separate features (X) and labels (y)\n- Initial shape: (132072, 42)"
        },
        {
            "step": "2. Label Encoding",
            "description": "Convert multi-class labels to binary (Normal vs Attack)",
            "details": "- Normal traffic: label = 0\n- All attack types: label = 1\n- Binary classification problem"
        },
        {
            "step": "3. One-Hot Encoding",
            "description": "Convert categorical features to numerical format",
            "details": "- protocol_type: TCP, UDP, ICMP → 3 binary columns\n- service: 70 different services → 70 binary columns\n- flag: 11 connection states → 11 binary columns\n- Total features after encoding: 122"
        },
        {
            "step": "4. Min-Max Scaling",
            "description": "Normalize all features to [0, 1] range",
            "details": "- Formula: X_scaled = (X - X_min) / (X_max - X_min)\n- Ensures all features have equal weight\n- Prevents features with large values from dominating"
        },
        {
            "step": "5. Train-Test Split",
            "description": "Split data into training (70%) and testing (30%) sets",
            "details": "- Training: 92,450 samples\n- Testing: 39,622 samples\n- Stratified split maintains class distribution"
        },
        {
            "step": "6. PCA Dimensionality Reduction",
            "description": "Reduce features from 122 to 29 using Principal Component Analysis",
            "details": "- Variance retention: 95%\n- Reduces computational complexity\n- Removes redundant/correlated features\n- Features reduced: 122 → 29"
        },
        {
            "step": "7. SMOTE Balancing",
            "description": "Balance training data using Synthetic Minority Over-sampling",
            "details": "- Original: Imbalanced (more attacks than normal)\n- After SMOTE: Balanced classes\n- Final training samples: 94,280\n- Prevents model bias toward majority class"
        }
    ]
    
    for i, step_info in enumerate(steps, 1):
        with st.expander(f"**{step_info['step']}**"):
            st.markdown(f"**Description:** {step_info['description']}")
            st.markdown("**Details:**")
            st.markdown(step_info['details'])
    
    st.markdown("### 📈 Data Transformation Visualization")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="metric-card">
            <h3>122 → 29</h3>
            <p>Feature Reduction (PCA)</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="metric-card">
            <h3>95%</h3>
            <p>Variance Retained</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("### 🔍 Before vs After Preprocessing")
    
    comparison_data = {
        'Aspect': ['Features', 'Training Samples', 'Test Samples', 'Feature Range', 'Class Balance'],
        'Before': ['42 (raw)', '92,450', '39,622', 'Varied scales', 'Imbalanced'],
        'After': ['29 (PCA)', '94,280', '37,792', '[0, 1] normalized', 'Balanced']
    }
    
    comparison_df = pd.DataFrame(comparison_data)
    st.table(comparison_df)
    
    if st.session_state.data:
        st.markdown("### 📊 Processed Data Sample (PCA Features)")
        
        data = st.session_state.data
        X_train = data['X_train'][:5]
        y_train = data['y_train'][:5]
        
        if isinstance(y_train, pd.Series):
            y_train = y_train.values
        
        processed_df = pd.DataFrame(X_train, columns=[f'PCA_{i+1}' for i in range(X_train.shape[1])])
        processed_df = processed_df.iloc[:, :10]
        processed_df['Label'] = ['Normal' if y == 0 else 'Attack' for y in y_train]
        
        st.dataframe(processed_df, use_container_width=True)
        
        st.info("**Note:** Only showing first 10 PCA components out of 29 for display purposes.")


def render_single_analysis_page():
    """Render packet analysis page"""
    st.title("Packet Analysis")
    
    if st.session_state.model is None or st.session_state.data is None:
        st.error("❌ Model or data not loaded. Please restart the application.")
        return
    
    st.markdown("""
    <div class="info-box">
        <p>
            Select a network packet from <b>test data</b> (unseen by model during training) 
            to get real-time intrusion detection with explainable AI insights using SHAP.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("### Select Network Packet")
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        sample_type = st.selectbox(
            "Choose packet type:",
            ["Random Packet", "Normal Traffic", "Attack Traffic"]
        )
    
    with col2:
        if st.button("New Sample", use_container_width=True):
            st.rerun()
    
    data = st.session_state.data
    X_test = data['X_test']
    y_test = data['y_test']
    
    if isinstance(y_test, pd.Series):
        y_test = y_test.values
    
    if sample_type == "Attack Traffic":
        attack_indices = np.where(y_test == 1)[0]
        sample_idx = np.random.choice(attack_indices)
    elif sample_type == "Normal Traffic":
        normal_indices = np.where(y_test == 0)[0]
        sample_idx = np.random.choice(normal_indices)
    else:
        sample_idx = np.random.randint(0, len(X_test))
    
    sample_data = X_test[sample_idx:sample_idx+1]
    true_label = y_test[sample_idx]
    
    st.success(f"✅ Loaded Test Packet #{sample_idx} | True Label: {'Attack' if true_label == 1 else 'Normal'}")
    
    with st.expander("View Packet Features (First 10 PCA Components)"):
        feature_df = pd.DataFrame({
            'Component': [f'PCA_{i+1}' for i in range(min(10, sample_data.shape[1]))],
            'Value': sample_data[0][:10]
        })
        st.dataframe(feature_df, use_container_width=True)
    
    st.markdown("---")
    
    if st.button("Analyze Packet", type="primary", use_container_width=True):
        
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        model = st.session_state.model
        
        status_text.text("🔍 Analyzing packet...")
        progress_bar.progress(33)
        time.sleep(0.5)
        
        prediction_proba = model.predict_proba(sample_data)[0]
        prediction = model.predict(sample_data)[0]
        
        status_text.text("🛡️ Assessing threat level...")
        progress_bar.progress(66)
        time.sleep(0.5)
        
        attack_prob = prediction_proba[1]
        
        if attack_prob < 0.3:
            threat_level = "LOW"
            action = "ALLOW"
        elif attack_prob < 0.7:
            threat_level = "MODERATE"
            action = "MONITOR"
        else:
            threat_level = "HIGH"
            action = "BLOCK"
        
        status_text.text("✅ Analysis complete!")
        progress_bar.progress(100)
        time.sleep(0.3)
        
        progress_bar.empty()
        status_text.empty()
        
        st.success("✅ Analysis Complete!")
        
        st.markdown("### Detection Result")
        
        st.markdown(f"""
        <div class="prediction-card">
            <h2>{"🚨 ATTACK DETECTED" if prediction == 1 else "✅ NORMAL TRAFFIC"}</h2>
            <p style="font-size: 1.2rem; margin-top: 1rem;">
                Attack Probability: {attack_prob:.1%}
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown(f"""
            <div class="metric-card">
                <h3>{threat_level}</h3>
                <p>Threat Level</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div class="metric-card">
                <h3>{action}</h3>
                <p>Recommended Action</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            is_correct = (prediction == true_label)
            st.markdown(f"""
            <div class="metric-card">
                <h3>{"✅ CORRECT" if is_correct else "❌ INCORRECT"}</h3>
                <p>vs True Label</p>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("### Probability Distribution")
        
        col1, col2 = st.columns(2)
        
        with col1:
            prob_df = pd.DataFrame({
                'Class': ['Normal', 'Attack'],
                'Probability': prediction_proba
            })
            
            fig = go.Figure(data=[
                go.Bar(
                    x=prob_df['Class'],
                    y=prob_df['Probability'],
                    text=[f'{p:.1%}' for p in prob_df['Probability']],
                    textposition='auto',
                    marker_color=['#00ff88' if i == 0 else '#ff3366' for i in range(2)]
                )
            ])
            
            fig.update_layout(
                title="Classification Probabilities",
                yaxis_title="Probability",
                template='plotly_white',
                height=400
            )
            
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            fig = go.Figure(go.Indicator(
                mode = "gauge+number+delta",
                value = attack_prob * 100,
                domain = {'x': [0, 1], 'y': [0, 1]},
                title = {'text': "Attack Probability %"},
                delta = {'reference': 50},
                gauge = {
                    'axis': {'range': [None, 100]},
                    'bar': {'color': "#0a4d68"},
                    'steps': [
                        {'range': [0, 30], 'color': "#d4edda"},
                        {'range': [30, 70], 'color': "#fff3cd"},
                        {'range': [70, 100], 'color': "#f8d7da"}
                    ],
                    'threshold': {
                        'line': {'color': "red", 'width': 4},
                        'thickness': 0.75,
                        'value': 70
                    }
                }
            ))
            
            fig.update_layout(height=400)
            st.plotly_chart(fig, use_container_width=True)
        
        st.markdown("### SHAP Explanation (Feature Importance)")
        
        with st.spinner("Calculating SHAP values..."):
            try:
                explainer = shap.TreeExplainer(model)
                shap_values = explainer.shap_values(sample_data)
                
                feature_names = [f'PCA_{i+1}' for i in range(sample_data.shape[1])]
                
                # Handle different SHAP value formats
                if isinstance(shap_values, list):
                    # Binary classification: [class_0_values, class_1_values]
                    shap_values_class1 = shap_values[1][0]
                    base_value = explainer.expected_value[1] if isinstance(explainer.expected_value, (list, np.ndarray)) else explainer.expected_value
                elif len(shap_values.shape) == 3:
                    # Shape: (n_samples, n_features, n_classes)
                    shap_values_class1 = shap_values[0, :, 1]
                    base_value = explainer.expected_value[1] if isinstance(explainer.expected_value, (list, np.ndarray)) else explainer.expected_value
                else:
                    # Shape: (n_samples, n_features)
                    shap_values_class1 = shap_values[0]
                    base_value = explainer.expected_value if not isinstance(explainer.expected_value, (list, np.ndarray)) else explainer.expected_value[0]
                
                # Create SHAP waterfall plot
                st.markdown("#### Waterfall Plot - Top 10 Features")
                fig, ax = plt.subplots(figsize=(10, 6))
                shap.waterfall_plot(
                    shap.Explanation(
                        values=shap_values_class1,
                        base_values=base_value,
                        data=sample_data[0],
                        feature_names=feature_names
                    ),
                    max_display=10,
                    show=False
                )
                st.pyplot(fig)
                plt.close()
                
                # Create SHAP force plot
                st.markdown("#### Force Plot - Feature Contributions")
                fig, ax = plt.subplots(figsize=(12, 3))
                shap.force_plot(
                    base_value,
                    shap_values_class1,
                    sample_data[0],
                    feature_names=feature_names,
                    matplotlib=True,
                    show=False
                )
                st.pyplot(fig)
                plt.close()
                
                # Create SHAP bar plot (manual implementation)
                st.markdown("#### Bar Plot - Feature Importance Magnitude")
                
                # Get top 10 features by absolute SHAP value
                feature_importance = np.abs(shap_values_class1)
                top_indices = np.argsort(feature_importance)[-10:][::-1]
                
                top_features = [feature_names[i] for i in top_indices]
                top_values = shap_values_class1[top_indices]
                
                fig = go.Figure()
                colors = ['#ff3366' if v > 0 else '#00ff88' for v in top_values]
                
                fig.add_trace(go.Bar(
                    y=top_features,
                    x=top_values,
                    orientation='h',
                    marker_color=colors,
                    text=[f'{v:.4f}' for v in top_values],
                    textposition='auto'
                ))
                
                fig.update_layout(
                    title="Top 10 Feature Contributions (SHAP Values)",
                    xaxis_title="SHAP Value (Impact on Prediction)",
                    yaxis_title="Feature",
                    height=500,
                    template='plotly_white'
                )
                
                st.plotly_chart(fig, use_container_width=True)
                
            except Exception as e:
                st.warning(f"SHAP visualization unavailable: {e}")
        
        st.session_state.prediction_history.append({
            'sample_idx': int(sample_idx),
            'prediction': int(prediction),
            'probability': float(attack_prob),
            'threat_level': threat_level,
            'action': action,
            'correct': bool(is_correct)
        })


def render_analytics_page():
    """Render model analytics page"""
    st.title("Model Analytics & Performance")
    
    st.markdown("### Model Performance Metrics")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
        <div class="metric-card">
            <h3>99.58%</h3>
            <p>Accuracy</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="metric-card">
            <h3>99.76%</h3>
            <p>Precision</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="metric-card">
            <h3>99.34%</h3>
            <p>Recall</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
        <div class="metric-card">
            <h3>99.55%</h3>
            <p>F1-Score</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("### Performance Visualization")
    
    metrics_data = {
        'Metric': ['Accuracy', 'Precision', 'Recall', 'F1-Score'],
        'Score': [99.58, 99.76, 99.34, 99.55]
    }
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatterpolar(
        r=metrics_data['Score'],
        theta=metrics_data['Metric'],
        fill='toself',
        name='Random Forest'
    ))
    
    fig.update_layout(
        polar=dict(radialaxis=dict(visible=True, range=[95, 100])),
        title="Model Performance Radar Chart",
        height=600
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("### Confusion Matrix (Test Set)")
    
    st.markdown("""
    <div class="info-box">
        <p>
            <b>True Negatives (Normal correctly identified):</b> 20,161<br>
            <b>False Positives (Normal misclassified as Attack):</b> 42<br>
            <b>False Negatives (Attack misclassified as Normal):</b> 116<br>
            <b>True Positives (Attack correctly identified):</b> 17,473
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    cm = np.array([[20161, 42], [116, 17473]])
    
    fig = go.Figure(data=go.Heatmap(
        z=cm,
        x=['Predicted Normal', 'Predicted Attack'],
        y=['Actual Normal', 'Actual Attack'],
        text=cm,
        texttemplate='%{text}',
        colorscale='Blues',
        showscale=True
    ))
    
    fig.update_layout(
        title="Confusion Matrix - Test Set Results",
        height=500
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("### Prediction History")
    
    if st.session_state.prediction_history:
        history_df = pd.DataFrame(st.session_state.prediction_history)
        st.dataframe(history_df, use_container_width=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.metric("Total Predictions", len(history_df))
            st.metric("Correct Predictions", history_df['correct'].sum())
        
        with col2:
            st.metric("Accuracy", f"{history_df['correct'].mean()*100:.2f}%")
            st.metric("Avg Attack Probability", f"{history_df['probability'].mean():.2%}")
    else:
        st.info("No predictions made yet. Try the Packet Analysis page!")
