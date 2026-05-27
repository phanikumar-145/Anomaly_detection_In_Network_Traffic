import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier
from lightgbm import LGBMClassifier
from sklearn.metrics import accuracy_score, classification_report, f1_score

# 1. Load the processed data
print("Loading data from processed_data.pkl...")
data = joblib.load(r'C:\My_projects\Network_traffic\models\processed_data.pkl')
X_train, X_test = data['X_train'], data['X_test']
y_train, y_test = data['y_train'], data['y_test']

# 2. Define Models (Updated to remove warnings)
models = {
    "Random Forest": RandomForestClassifier(n_estimators=100, random_state=42),
    "XGBoost": XGBClassifier(eval_metric='logloss', random_state=42),
    "LightGBM": LGBMClassifier(random_state=42, verbose=-1)
}

# 3. Training, Saving, and Evaluation
results = []
print(f"Training on {len(X_train)} balanced samples...")

for name, model in models.items():
    print(f"\nTraining {name}...")
    model.fit(X_train, y_train)
    
    # Save the model immediately
    file_name = f"{name.lower().replace(' ', '_')}_model.pkl"
    joblib.dump(model, file_name)
    print(f"Saved: {file_name}")
    
    # Evaluate
    preds = model.predict(X_test)
    acc = accuracy_score(y_test, preds)
    f1 = f1_score(y_test, preds)
    results.append({"Model": name, "Accuracy": acc, "F1-Score": f1})
    
    print(f"--- {name} Results ---")
    print(classification_report(y_test, preds))

# 4. Final Comparison Table
results_df = pd.DataFrame(results).sort_values(by="Accuracy", ascending=False)
print("\n" + "="*40)
print("        FINAL MODEL PERFORMANCE")
print("="*40)
print(results_df.to_string(index=False))