import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import joblib
import os

# 1. Get the absolute path of the directory where this script lives
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, 'predictive_maintenance.csv')
MODEL_PATH = os.path.join(BASE_DIR, 'machine_model.pkl')

# 2. Load data
if not os.path.exists(DATA_PATH):
    print(f"Error: Could not find {DATA_PATH}. Make sure the CSV is in the ml_model folder.")
else:
    df = pd.read_csv(DATA_PATH)

    # 3. Features selection
    features = ['Air temperature [K]', 'Process temperature [K]', 
                'Rotational speed [rpm]', 'Torque [Nm]', 'Tool wear [min]']
    X = df[features]
    y = df['Target']

    # 4. Train
    print("Training the model... please wait.")
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    model = RandomForestClassifier(n_estimators=100)
    model.fit(X_train, y_train)

    # 5. Save the model in the same folder as the script
    joblib.dump(model, MODEL_PATH)
    print(f"Success! Model saved at: {MODEL_PATH}")