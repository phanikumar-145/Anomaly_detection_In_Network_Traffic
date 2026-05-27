"""
Styles for Network Intrusion Detection Streamlit App
"""

CUSTOM_CSS = """
<style>
    /* Main theme colors - Cybersecurity theme */
    :root {
        --primary-color: #00d4ff;
        --secondary-color: #0a4d68;
        --success-color: #00ff88;
        --warning-color: #ffaa00;
        --danger-color: #ff3366;
    }
    
    /* Global font size increase */
    html, body, [class*="css"] {
        font-size: 18px;
    }
    
    /* Streamlit headers */
    h1 {
        font-size: 2.5rem !important;
    }
    
    h2 {
        font-size: 1.8rem !important;
    }
    
    h3 {
        font-size: 1.5rem !important;
    }
    
    h4 {
        font-size: 1.3rem !important;
    }
    
    /* Paragraph and text */
    p, div, span, label {
        font-size: 1.2rem !important;
    }
    
    /* Header styling */
    .main-header {
        background: linear-gradient(135deg, #0a4d68 0%, #001f3f 100%);
        padding: 1.2rem 1.5rem !important;
        border-radius: 15px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 8px 16px rgba(0,0,0,0.3);
        border: 2px solid #00d4ff;
    }
    
    .main-header h1 {
        margin: 0 !important;
        padding: 0 !important;
        font-size: 3rem !important;
        font-weight: 800 !important;
        text-shadow: 0 0 20px rgba(0, 212, 255, 0.5) !important;
        line-height: 1.2 !important;
    }
    
    .main-header p {
        margin: 0.5rem 0 0 0;
        font-size: 1.5rem !important;
        opacity: 0.9;
    }
    
    /* Metric cards */
    .metric-card {
        background: linear-gradient(135deg, #0a4d68 0%, #001f3f 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 12px;
        text-align: center;
        box-shadow: 0 6px 12px rgba(0,0,0,0.2);
        margin: 0.5rem 0;
        border: 1px solid #00d4ff;
    }
    
    .metric-card h3 {
        margin: 0;
        font-size: 2.5rem !important;
        font-weight: 700;
        text-shadow: 0 0 10px rgba(0, 212, 255, 0.5);
    }
    
    .metric-card p {
        margin: 0.5rem 0 0 0;
        font-size: 1.2rem !important;
        opacity: 0.9;
    }
    
    /* Prediction card */
    .prediction-card {
        background: linear-gradient(135deg, #0a4d68 0%, #001f3f 100%);
        padding: 2rem;
        border-radius: 15px;
        color: white;
        text-align: center;
        margin: 1.5rem 0;
        box-shadow: 0 8px 20px rgba(0, 212, 255, 0.4);
        border: 2px solid #00d4ff;
    }
    
    .prediction-card h2 {
        margin: 0;
        font-size: 3rem !important;
        font-weight: 700;
        text-shadow: 0 0 20px rgba(0, 212, 255, 0.5);
    }
    
    .prediction-card p {
        font-size: 1.5rem !important;
    }
    
    /* Alert badges */
    .alert-safe {
        background: linear-gradient(135deg, #00ff88 0%, #00cc66 100%);
        color: #001f3f;
        padding: 0.5rem 1.5rem;
        border-radius: 25px;
        font-weight: 700;
        font-size: 1.2rem !important;
        display: inline-block;
    }
    
    .alert-warning {
        background: linear-gradient(135deg, #ffaa00 0%, #ff8800 100%);
        color: white;
        padding: 0.5rem 1.5rem;
        border-radius: 25px;
        font-weight: 700;
        font-size: 1.2rem !important;
        display: inline-block;
    }
    
    .alert-danger {
        background: linear-gradient(135deg, #ff3366 0%, #cc0044 100%);
        color: white;
        padding: 0.5rem 1.5rem;
        border-radius: 25px;
        font-weight: 700;
        font-size: 1.2rem !important;
        display: inline-block;
    }
    
    /* Info box */
    .info-box {
        background: rgba(0, 212, 255, 0.1);
        border-left: 4px solid #00d4ff;
        padding: 1.5rem;
        border-radius: 8px;
        margin: 1rem 0;
    }
    
    .info-box p {
        font-size: 1.2rem !important;
    }
    
    /* Buttons */
    .stButton>button {
        width: 100%;
        background: linear-gradient(135deg, #0a4d68 0%, #001f3f 100%);
        color: white;
        border: 1px solid #00d4ff;
        border-radius: 10px;
        padding: 0.75rem;
        font-weight: 700;
        font-size: 1.2rem !important;
        transition: all 0.3s ease;
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 12px rgba(0, 212, 255, 0.4);
        border: 1px solid #00ff88;
    }
    
    /* Dataframe and tables */
    .dataframe {
        font-size: 1.1rem !important;
    }
    
    /* Selectbox and inputs */
    .stSelectbox label, .stTextInput label {
        font-size: 1.2rem !important;
    }
    
    /* Metrics */
    [data-testid="stMetricValue"] {
        font-size: 2rem !important;
    }
    
    [data-testid="stMetricLabel"] {
        font-size: 1.2rem !important;
    }
    
    /* Sidebar text size reduction */
    .css-1d391kg, [data-testid="stSidebar"] {
        font-size: 0.9rem !important;
    }
    
    [data-testid="stSidebar"] h1 {
        font-size: 2rem !important;
    }
    
    [data-testid="stSidebar"] h3 {
        font-size: 1.2rem !important;
    }
    
    [data-testid="stSidebar"] p, 
    [data-testid="stSidebar"] div, 
    [data-testid="stSidebar"] span,
    [data-testid="stSidebar"] label {
        font-size: 0.9rem !important;
    }
    
    [data-testid="stSidebar"] .stButton>button {
        font-size: 0.95rem !important;
    }
    
    [data-testid="stSidebar"] [data-testid="stMetricValue"] {
        font-size: 1.3rem !important;
    }
    
    [data-testid="stSidebar"] [data-testid="stMetricLabel"] {
        font-size: 0.85rem !important;
    }
</style>
"""
