import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler
from sklearn.model_selection import train_test_split
from sklearn.decomposition import PCA
from sklearn.utils import resample
import joblib
import os

# 1. Configuration
DATA_PATH = r'C:\My_projects\Network_traffic\data\KDDTrain+.csv'
OUTPUT_PATH = 'processed_data.pkl'

columns = [
    'duration','protocol_type','service','flag','src_bytes','dst_bytes','land','wrong_fragment',
    'urgent','hot','num_failed_logins','logged_in','num_compromised','root_shell','su_attempted',
    'num_root','num_file_creations','num_shells','num_access_files','num_outbound_cmds',
    'is_host_login','is_guest_login','count','srv_count','serror_rate','srv_serror_rate',
    'rerror_rate','srv_rerror_rate','same_srv_rate','diff_srv_rate','srv_diff_host_rate',
    'dst_host_count','dst_host_srv_count','dst_host_same_srv_rate','dst_host_diff_srv_rate',
    'dst_host_same_src_port_rate','dst_host_srv_diff_host_rate','dst_host_serror_rate',
    'dst_host_srv_serror_rate','dst_host_rerror_rate','dst_host_srv_rerror_rate','label','difficulty'
]

# 2. Loading
print("Step 1: Loading Dataset...")
if not os.path.exists(DATA_PATH):
    print(f"Error: Could not find file at {DATA_PATH}")
    exit()

df = pd.read_csv(DATA_PATH, names=columns)

# 3. Labeling (Normal vs Anomaly)
df['binary_label'] = df['label'].apply(lambda x: 0 if x == 'normal' else 1)
df = df.drop(['label', 'difficulty'], axis=1)

# 4. One-Hot Encoding
print("Step 2: One-Hot Encoding Categorical Data...")
df = pd.get_dummies(df, columns=['protocol_type', 'service', 'flag'])

# 5. Scaling
print("Step 3: Applying Min-Max Scaling...")
scaler = MinMaxScaler()
numeric_cols = df.columns.drop('binary_label')
df[numeric_cols] = scaler.fit_transform(df[numeric_cols])

# 6. Train/Test Split (70/30 split)
X = df.drop('binary_label', axis=1)
y = df['binary_label']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42, stratify=y)

# 7. PCA (Dimensionality Reduction)
print("Step 4: Feature Engineering by applying PCA (95% Variance Retention)...")
pca = PCA(n_components=0.95)
X_train_pca = pca.fit_transform(X_train)
X_test_pca = pca.transform(X_test)
print(f"Features reduced from {X_train.shape[1]} to {X_train_pca.shape[1]}")

# 8. Balancing (Manual Oversampling to avoid imblearn errors)
print("Step 5: Balancing Training Data...")
train_df = pd.DataFrame(X_train_pca)
train_df['target'] = y_train.values

df_normal = train_df[train_df.target == 0]
df_attack = train_df[train_df.target == 1]

# Upsample the minority class
if len(df_normal) > len(df_attack):
    df_attack_upsampled = resample(df_attack, replace=True, n_samples=len(df_normal), random_state=42)
    final_train = pd.concat([df_normal, df_attack_upsampled])
else:
    df_normal_upsampled = resample(df_normal, replace=True, n_samples=len(df_attack), random_state=42)
    final_train = pd.concat([df_attack, df_normal_upsampled])

X_train_final = final_train.drop('target', axis=1).values
y_train_final = final_train['target'].values

# 9. Save Data
print(f"Saving processed data... (Final size: {len(X_train_final)} samples)")
joblib.dump({
    'X_train': X_train_final, 'X_test': X_test_pca,
    'y_train': y_train_final, 'y_test': y_test
}, OUTPUT_PATH)
print("Success! data_processing.py finished.")