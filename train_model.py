import pandas as pd
import numpy as np
import joblib
import os
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix
from phishing_detector import get_email_feature_matrix, get_url_feature_matrix

def evaluate_model(name, model, X_test, y_test):
    predictions = model.predict(X_test)
    acc = accuracy_score(y_test, predictions)
    prec = precision_score(y_test, predictions)
    rec = recall_score(y_test, predictions)
    f1 = f1_score(y_test, predictions)
    cm = confusion_matrix(y_test, predictions)
    
    print(f"--- {name} ---")
    print(f"Accuracy: {acc:.4f}")
    print(f"Precision: {prec:.4f}")
    print(f"Recall: {rec:.4f}")
    print(f"F1 Score: {f1:.4f}")
    print(f"Confusion Matrix: \n{cm}\n")
    return model, acc, f1

def train_and_select_best(X, y, dataset_name):
    print(f"\nTraining Models on {dataset_name} dataset... ({len(X)} samples)")
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    models = {
        "Logistic Regression": LogisticRegression(max_iter=1000),
        "Decision Tree": DecisionTreeClassifier(random_state=42),
        "Random Forest": RandomForestClassifier(n_estimators=100, random_state=42)
    }
    
    best_model = None
    best_score = 0
    best_name = ""
    
    for name, ml_model in models.items():
        ml_model.fit(X_train, y_train)
        model, acc, f1 = evaluate_model(name, ml_model, X_test, y_test)
        
        # Choosing the best model based on F1 score as it's typically better for imbalanced or critical classification
        if f1 > best_score:
            best_score = f1
            best_model = model
            best_name = name
            
    print(f"=> Best {dataset_name} Model Selected: {best_name} with F1: {best_score:.4f}")
    return best_model

if __name__ == "__main__":
    os.makedirs('models', exist_ok=True)
    
    # 1. Train Email Model
    print("\n--- Processing Email Dataset ---")
    df_emails = pd.read_csv('data/emails.csv')
    print("Extracting Email Features...")
    X_email = get_email_feature_matrix(df_emails['text'])
    y_email = df_emails['label']
    best_email_model = train_and_select_best(X_email, y_email, "Email")
    
    joblib.dump(best_email_model, 'models/email_model.pkl')
    print("Saved best email model to models/email_model.pkl")
    
    # 2. Train URL Model
    print("\n--- Processing URL Dataset ---")
    df_urls = pd.read_csv('data/urls.csv')
    print("Extracting URL Features...")
    X_url = get_url_feature_matrix(df_urls['url'])
    y_url = df_urls['label']
    best_url_model = train_and_select_best(X_url, y_url, "URL")
    
    joblib.dump(best_url_model, 'models/url_model.pkl')
    print("Saved best url model to models/url_model.pkl")

    print("\nModel Pipeline Completed Successfully!")
