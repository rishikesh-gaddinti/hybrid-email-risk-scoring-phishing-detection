# Hybrid AI-Based Phishing Detection using Email Content Analysis and URL Intelligence with Risk Scoring

## 1. Problem Statement
Phishing emails and phishing websites are fraudulent attempts to obtain sensitive information such as usernames, passwords, and credit card details by disguising as a trustworthy entity. They remain one of the most prominent cyber threats globally.
Single-method detection—such as checking only an email's text or only URL blocklists—has severe limitations. Attackers often embed clean URLs in highly deceptive emails or mask malicious URLs within benign-looking messages. A hybrid detection approach is needed to analyze both the semantic characteristics of the email content and the structural properties of embedded URLs to achieve robust defense against rapidly mutating phishing techniques.

## 2. Objectives
* Detect phishing emails through semantic and NLP-driven keyword parsing.
* Detect phishing URLs through structural parsing and domain intelligence.
* Employ hybrid risk scoring combining probabilities from both detection vectors.
* Display an interpretable quantitative percentage risk alongside qualitative confidence.
* Implement a simple AI model that is computationally efficient.
* Ensure fast prediction capable of near real-time assessment.

## 3. System Architecture
```
Input Email + URL -> Feature Extraction -> Preprocessing -> ML Model -> Risk Scoring Module -> Output Result
```
The system utilizes dual pre-trained models. The input flows into parallel feature extractors and is then fed to the corresponding classifier. Finally, probabilities are aggregated in the Risk Scoring Module.

## 4. Workflow
1. User enters email text.
2. User enters URL.
3. Feature extraction engine calculates text and domain statistics.
4. Model prediction utilizes Scikit-learn to assess phishing likelihood.
5. Risk score calculation assigns a weighted percentage combining URL and Email findings.
6. Display result via Streamlit interface.

## 5. Data Flow Model
* **Email Input** -> Email Feature Extraction -> ML Model (Random Forest selected) -> Intermediate Email Score
* **URL Input** -> URL Feature Extraction -> ML Model (Random Forest selected) -> Intermediate URL Score
* **Both Results** -> Risk Scoring Engine -> Final Output Dashboard

## 6. Model Pipeline
1. **Dataset**: Loaded `emails.csv` and `urls.csv` (1000 records each).
2. **Cleaning**: Normalized casing, handled unparseable data.
3. **Feature Engineering**: Used string heuristics and urllib to isolate risk vectors.
4. **Train/Test Split**: 80/20 train/test separation.
5. **Model Training**: Evaluated Logistic Regression, Decision tree, and Random Forest.
6. **Prediction**: Generated probabilistic inferences.
7. **Risk Calculation**: Aggregated and scaled (0-100%).

## 7. Dataset
We utilized two focused datasets synthesized for the purpose of this EDP setup out-of-the-box.
- **Phishing Email Dataset (`data/emails.csv`)**: 1000 samples. Labels: `1` (Phishing), `0` (Safe).
- **Phishing URL Dataset (`data/urls.csv`)**: 1000 samples. Labels: `1` (Phishing), `0` (Safe).
*Note: Run `generate_data.py` to create or reset the datasets before model training.*

## 8. Machine Learning Models
Three simple models were evaluated:
- **Logistic Regression**: Baseline linear classification.
- **Decision Tree**: Nonlinear boundary evaluation with high interpretability.
- **Random Forest**: Ensemble learning method that yielded the highest performance, thus selected globally for `email_model.pkl` and `url_model.pkl`.

## 9. Evaluation Metrics
The models evaluate and print the following metrics during training (`train_model.py`):
- Accuracy
- Precision
- Recall
- F1 Score
- Confusion Matrix

## 10. Technologies
* Python (Core Application)
* Scikit-learn (Machine Learning Engine)
* Pandas (Data manipulation)
* Numpy (Matrix operations)
* Streamlit (User Interface)
* Matplotlib/Joblib (Model persistence and tooling)

## 11. Deliverables
All generated components within this repository:
1. Complete Python code: Everything runs logically within `.py` configurations.
2. Training code: `train_model.py` and `generate_data.py`.
3. Prediction code: `phishing_detector.py`.
4. Risk scoring logic: Modularized in the `PhishingDetector` class.
5. Simple and effective UI: `app.py` provides an interactive, actionable summary interface.
6. Results: Metrics output and interactive results display.

## 12. IEEE Research Paper
A 4-page equivalent IEEE formatted research paper is available in `IEEE_Research_Paper.txt`.

## 13. Innovation
* **Hybrid email + URL detection**: Evaluates cross-channel attack strategies instead of isolated vectors.
* **Risk percentage scoring**: Distills complex probabilistic AI outputs into understandable (0-100%) thresholds.
* **Lightweight AI model**: Feature-extraction-based modeling bypasses the need for high-end GPUs, providing rapid deployment potential.

## 14. Keep Project Simple
This project fulfills the Engineering Design Project (EDP) parameters perfectly:
- Completely implementable locally with minimal steps.
- Lightweight: Model inferences take milliseconds.
- IEEE suitable architecture and problem statement.
- Clean and working code!

---
## Quick Start

1. Install requirements:
   `pip install -r requirements.txt`

2. Generate Data:
   `python generate_data.py`

3. Train Models:
   `python train_model.py`

4. Run App:
   `streamlit run app.py`
