

# AI-Powered Predictive Maintenance Decision Support System

An AI-powered predictive maintenance system designed to identify machines at risk of failure and support maintenance decision-making using industrial sensor data.

The system combines machine-learning-based failure prediction with sensor abnormality analysis, machine health scoring, maintenance priority classification, and maintenance recommendations.

# Objectives

- Predict machine failure risk using machine learning
- Analyze industrial sensor conditions
- Calculate machine health scores
- Classify maintenance priorities
- Identify abnormal sensors
- Provide actionable maintenance recommendations
- Present results through an interactive Streamlit dashboard

# Machine Learning

Multiple classification models were evaluated:

- MLP Classifier
- Logistic Regression
- Random Forest
- XGBoost

XGBoost was selected as the final model based on its performance on the predictive maintenance dataset.

The final model uses an optimized classification threshold of 0.45.

# Evaluation

The system evaluates the final model using:

- Precision
- Recall
- F1-score
- ROC-AUC
- Confusion Matrix

The project also performs actual-failure validation to measure how many real failures were detected by MaintAI.

# Sensor Analysis

It analyzes:

- Torque [Nm]
- Rotational speed [rpm]
- Tool wear [min]
- Air temperature [K]
- Process temperature [K]

Healthy sensor ranges are calculated from the training data and used to identify abnormal sensor conditions.

## Machine Health

The system generates:

- Sensor Health Score
- Machine Health Score
- Machine Status
- Failure Probability

Machine status is categorized into:

- Excellent
- Healthy
- Warning
- High Risk
- Critical

# Maintenance Priority

Machines are classified into four maintenance priorities:

| Priority | Meaning |
|---|---|
| P1 - Immediate | Immediate inspection required |
| P2 - Urgent | Urgent maintenance attention |
| P3 - Scheduled | Maintenance can be scheduled |
| P4 - Monitor | Continue monitoring |

# Decision Support

Based on failure risk, sensor health, and machine condition, the system generates maintenance recommendations for individual machines.

# Streamlit Dashboard

The interactive dashboard provides:

- Maintenance priority summary
- Machines requiring attention
- Top maintenance priorities
- Machine health overview
- Machine inspector
- Sensor analysis
- Recommended maintenance action

# Project Structure

```text
PredictiveMaintenance/
│
├── app.py
├── predictivemaintenance.ipynb
├── requirements.txt
├── predictive_maintenance_results.csv
├── healthy_ranges.csv
├── predictive_maintenance_final_metrics.csv
└── predictive_maintenance_xgb_model.pkl