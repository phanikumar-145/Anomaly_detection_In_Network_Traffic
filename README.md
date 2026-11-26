# Network Traffic Anomaly Detection

A machine-learning-based network intrusion detection project that classifies network traffic as normal or anomalous. The project includes a Streamlit dashboard for exploring the dataset, reviewing preprocessing steps, analyzing selected test samples, and viewing model analytics.

## Project Overview

The application is built around the KDD Cup 1999 network intrusion detection dataset. The preprocessing code converts the original traffic labels into a binary target:

- `0`: Normal traffic
- `1`: Attack traffic

The training script compares three classification algorithms:

- Random Forest
- XGBoost
- LightGBM

The Streamlit application loads the saved model and processed data to demonstrate predictions and model explanations.

## Features

- Streamlit dashboard with multiple navigation pages.
- Dataset overview and sample exploration.
- Data preprocessing using one-hot encoding, Min-Max scaling, train-test splitting, and PCA.
- Training script for comparing Random Forest, XGBoost, and LightGBM.
- Binary classification of normal and attack traffic.
- Packet/sample analysis using saved test data.
- Prediction probability and threat-level display.
- SHAP-based feature contribution visualizations.
- Model analytics and prediction history during the application session.

## Technology Stack

- Python
- Streamlit
- Pandas and NumPy
- Scikit-learn
- Random Forest
- XGBoost
- LightGBM
- PCA
- Plotly
- SHAP
- Matplotlib
- Joblib

## Repository Structure

```text
Anomaly_detection_In_Network_Traffic/
├── data/
├── models/
├── src/
│   ├── pages.py
│   ├── model_loader.py
│   ├── styles.py
│   └── ui_components.py
├── app.py
├── data_processing.py
├── train_model.py
├── best_model.pkl
├── processed_data.pkl
├── requirements.txt
├── .gitignore
└── README.md
```

The exact contents of the `data/` and `models/` directories may vary depending on the dataset and model files you keep locally.

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/phanikumar-145/Anomaly_detection_In_Network_Traffic.git
cd Anomaly_detection_In_Network_Traffic
```

### 2. Create a virtual environment

**Windows PowerShell**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS/Linux**

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit application

```bash
streamlit run app.py
```

Streamlit will print a local URL in the terminal. Open that URL in your browser.

## Data Preparation and Model Training

The repository includes separate scripts for preprocessing and model training:

```bash
python data_processing.py
python train_model.py
```

Run these only after checking and correcting the dataset and output paths in the scripts. The current scripts contain machine-specific Windows paths, so they will not work on another computer without path changes.

The training script expects the processed training data in the location configured inside `train_model.py`. The Streamlit application expects `best_model.pkl` and `processed_data.pkl` to be available at the project root, as used by `src/model_loader.py`.

## Application Pages

- **Problem Statement:** Describes the network intrusion detection objective.
- **Dataset Information:** Shows dataset details, class distribution, and sample records.
- **Dataset Preprocessing:** Explains encoding, scaling, PCA, and class balancing.
- **Model Training / Analytics:** Displays model performance information.
- **Packet Analysis:** Selects a sample from the saved test set, predicts whether it is normal or an attack, and displays probability and SHAP explanations.

## Important Implementation Notes

- The current application analyzes selected samples from the saved test dataset. It does not capture live packets from a network interface.
- The preprocessing script currently uses an absolute Windows dataset path. Replace it with a relative or configurable path before running it on another machine.
- The training script also uses an absolute Windows path for its processed-data input.
- The Streamlit app loads `best_model.pkl` and `processed_data.pkl` from the repository root. Keep these files available when running the dashboard.
- The displayed accuracy and other performance figures are values currently written into the dashboard code. Re-evaluate the model on the intended test set before presenting them as independently verified results.
- Pickle files should only be loaded from trusted sources because deserializing untrusted pickle files can execute code.

## Suggested Improvements

- Replace machine-specific paths with configurable paths based on `pathlib`.
- Save the fitted scaler, PCA transformer, and feature-column mapping together with the model so inference uses exactly the same preprocessing.
- Add a reproducible evaluation report with precision, recall, F1-score, and a confusion matrix.
- Add tests for preprocessing and prediction.
- Add a supported way to upload a network-flow CSV for batch analysis.
- Consider a deployment-safe model artifact format and document model/data versions.

## Disclaimer

This is an educational machine-learning demonstration. Its predictions and suggested threat levels should not be used as the sole basis for real-world network blocking or security decisions.
