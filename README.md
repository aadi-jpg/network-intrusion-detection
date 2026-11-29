
# Network Intrusion Detection Using Explainable Machine Learning

## Project Overview

This project develops a machine learning-based Network
Intrusion Detection System using the CICIDS2017 dataset.

It compares different machine learning algorithms and
class imbalance handling techniques to investigate
minority-class attack detection.

Explainable AI using SHAP is integrated to interpret
model predictions.

## Technologies

- Python
- Pandas
- NumPy
- Scikit-learn
- Imbalanced-learn
- SHAP
- Streamlit
- Matplotlib
- Seaborn
- Joblib

## Machine Learning Models

### Algorithms
1. Random Forest
2. Logistic Regression

### Imbalance Techniques
1. Baseline
2. Class Weighted
3. SMOTE

Six configurations will be evaluated.

## Project Structure

- app.py: Streamlit application
- train.py: Model training
- model_service.py: Model loading and predictions
- preprocessing.py: Dataset preprocessing
- evaluation.py: Model evaluation
- explainability.py: SHAP explanations
- config.py: Shared configuration

## Dataset

CICIDS2017.

Raw dataset files are not included in this repository.

## Installation

Create a virtual environment:

python -m venv .venv

Activate on Windows:

.venv\Scripts\Activate.ps1

Install dependencies:

pip install -r requirements.txt

## Execution

Training and dashboard execution instructions
will be added as the pipeline is completed.

## Team

Four-member CSE engineering mini-project.
