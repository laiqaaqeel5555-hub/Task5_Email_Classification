# Task 5 — Email Classification System

Classifies emails into: Spam | Promotion | Social | Important

## Install
```bash
pip install -r requirements.txt
```

## Run
```bash
python email_classifier.py
```

## Features
- 240 samples (60 per category)
- TF-IDF with 1–3 gram features
- Models: Logistic Regression · Naive Bayes · LinearSVC
- Accuracy · Precision · Recall · F1 · Confusion Matrix
- Accuracy: **87.50%**
- Confidence score per prediction
- Seaborn confusion matrix heatmap
- Top keywords per category (chart + terminal)
- Batch CSV classification
- Model saved with joblib
- CLI menu (Single + Bulk input)
