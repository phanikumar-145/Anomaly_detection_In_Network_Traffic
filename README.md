# Network Traffic Anomaly Detection Using Machine Learning

## Project Overview

This project is a machine learning-based Network Intrusion Detection System (NIDS) designed to identify suspicious network traffic and distinguish normal connections from potential attacks.

The application uses a trained Random Forest classifier to analyze network traffic samples and predict whether the traffic is normal or malicious. It provides an interactive Streamlit dashboard for exploring the dataset, understanding preprocessing steps, reviewing model training results, and analyzing individual network traffic samples.

## Key Features

- Network intrusion detection using machine learning.
- Binary classification of network traffic as Normal or Attack.
- Data preprocessing and feature engineering.
- One-hot encoding of categorical features.
- Min-Max scaling for numerical features.
- Principal Component Analysis for dimensionality reduction.
- Training and comparison of multiple machine learning models.
- Interactive dashboard built with Streamlit.
- Packet analysis with attack probability and threat level.
- Visual analytics and model evaluation.
- SHAP-based explainable AI functionality in the analysis interface.

## Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| Machine Learning Models | Random Forest, XGBoost, LightGBM |
| Dimensionality Reduction | PCA |
| Data Visualization | Plotly, Matplotlib |
| Explainable AI | SHAP |
| Web Application | Streamlit |
| Model Serialization | Joblib |

## Dataset

This project uses the KDD Cup 1999 Network Intrusion Detection Dataset.

The dataset contains network connection records with features describing connection duration, protocol type, service, source and destination bytes, login activity, connection errors, and other network characteristics.

The original attack labels are converted into two categories:

| Label | Meaning |
|---|---|
| 0 | Normal Traffic |
| 1 | Attack Traffic |

The system focuses on binary classification rather than identifying individual attack categories.

## Machine Learning Workflow

### 1. Data Loading

Load the network traffic dataset and assign the required column names.

### 2. Data Preprocessing

The preprocessing pipeline includes:

- Converting attack labels into binary categories.
- Applying one-hot encoding to categorical columns.
- Applying Min-Max scaling to numerical features.
- Splitting the dataset into training and testing sets.

### 3. Dimensionality Reduction

Principal Component Analysis (PCA) reduces the number of input features while retaining 95% of the variance.

### 4. Class Balancing

The training dataset is balanced through oversampling of the minority class.

### 5. Model Training

The project compares three machine learning algorithms:

- Random Forest Classifier
- XGBoost Classifier
- LightGBM Classifier

### 6. Model Evaluation

The models are evaluated using:

- Accuracy
- F1-score
- Classification report

The training script compares model performance and saves the trained models.

### 7. Network Traffic Prediction

The Streamlit application loads the saved Random Forest model and predicts whether a selected network traffic sample is normal or an attack.

## Application Features

### Problem Statement

Introduces the network security problem and explains the purpose of the intrusion detection system.

### Dataset Information

Displays dataset information, feature categories, class distribution, and sample records.

### Dataset Preprocessing

Explains the preprocessing pipeline, feature scaling, dimensionality reduction, and class balancing.

### Model Training

Provides the model training and performance analysis section.

### Packet Analysis

Allows users to select a random network traffic sample, normal traffic, or attack traffic.

The application displays:

- Predicted traffic category.
- Attack probability.
- Threat level.
- Recommended action.
- Prediction correctness compared with the actual label.
- Probability distribution.

The application uses the following threat-level rules:

| Attack Probability | Threat Level | Suggested Action |
|---|---|---|
| Below 30% | Low | Allow |
| 30% to below 70% | Moderate | Monitor |
| 70% or above | High | Block |

These are application-defined decision thresholds, not automatic network firewall actions.

## Project Structure

```text
Anomaly_detection_In_Network_Traffic/
|
├── data/
|   └── KDDTrain+.csv
|
├── models/
|
├── src/
|   ├── styles.py
|   ├── model_loader.py
|   ├── ui_components.py
|   └── pages.py
|
├── app.py
├── data_processing.py
├── train_model.py
├── best_model.pkl
├── processed_data.pkl
├── Anomaly_Detection_in_Network_Traffic_Using_Advanced_Machine_Learning_Techniques.pdf
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/phanikumar-145/Anomaly_detection_In_Network_Traffic.git
```

### 2. Navigate to the Project Directory

```bash
cd Anomaly_detection_In_Network_Traffic
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

Install the libraries used by the project:

```bash
pip install streamlit pandas numpy scikit-learn joblib xgboost lightgbm plotly matplotlib pillow shap
```

### 5. Prepare the Dataset and Model Files

Place the KDDTrain+.csv dataset in the data directory.

The application also requires the saved model and processed dataset files:

- best_model.pkl
- processed_data.pkl

The repository includes these saved files. Ensure they are available in the expected locations before starting the application.

### 6. Run the Application

```bash
streamlit run app.py
```

The Streamlit application will open in your browser.

## Model Prediction

The trained Random Forest classifier produces predictions and probability estimates for network traffic samples.

The application interprets the prediction as:

- Normal Traffic: The model classifies the network connection as normal.
- Attack Traffic: The model classifies the network connection as potentially malicious.

The attack probability is used to determine the displayed threat level and suggested action.

## Future Improvements

- Support live network traffic monitoring.
- Add real-time packet capture and analysis.
- Identify individual attack categories instead of binary classification.
- Improve model evaluation using precision, recall, ROC-AUC, and confusion matrices.
- Add more recent network traffic datasets.
- Improve model explainability with detailed SHAP visualizations.
- Add alert notifications for suspicious network activity.
- Deploy the application for centralized network monitoring.

## Disclaimer

This project is developed for educational and research purposes. Model predictions should not be treated as a replacement for professional network security systems. The suggested Allow, Monitor, and Block actions are displayed by the application and do not directly control network traffic.

## Author

**Phani Kumar**

AI/ML and Generative AI Developer

GitHub: https://github.com/phanikumar-145
