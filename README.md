# HealthGuardian AI
### Intelligent Diabetes Risk Prediction and Personalized Health Recommendation System

## 1. Project Overview
HealthGuardian AI is a machine learning-based web application designed to assess the preliminary risk of diabetes using health-related parameters. It uses a trained Random Forest Classifier to generate predictions and provide general health recommendations.

## 2. Problem Statement
Diabetes risk can be associated with several health factors, such as age, BMI, HbA1c level and blood glucose level. This project aims to develop a system that uses these parameters to provide a preliminary diabetes risk assessment.

## 3. Key Features
- Diabetes risk prediction using Machine Learning.
- User-friendly Streamlit interface.
- Assessment based on eight health-related inputs.
- Prediction probability and risk category.
- General health recommendations.
- Downloadable PDF report.

## 4. Technologies Used
- Python
- Pandas and NumPy
- Scikit-learn
- Streamlit
- Matplotlib and Seaborn
- Joblib
- Jupyter Notebook

## 5. Dataset Description
The project uses a diabetes prediction dataset containing 100,000 initial records and 9 columns, including 8 input features and one target variable. After removing 3,854 duplicate records, 96,146 records remained.

**Input Features:** Gender, Age, Hypertension, Heart Disease, Smoking History, BMI, HbA1c Level and Blood Glucose Level.

**Target Variable:** Diabetes.

## 6. Model Development
- Data cleaning and preprocessing.
- Duplicate removal and outlier analysis.
- One-Hot Encoding for categorical data.
- Standard Scaling for numerical data.
- 80:20 train-test split.
- Random Forest Classifier.
- Hyperparameter tuning using GridSearchCV.

## 7. Model Performance

| Metric | Score |
|---|---:|
| Accuracy | 97.13% |
| Precision | 98.64% |
| Recall | 68.40% |
| F1-Score | 80.78% |
| ROC-AUC | 96.96% |

## 8. Project Structure
The repository contains the Streamlit application, assessment and about pages, assets, trained model, preprocessing pipeline, dataset, Jupyter Notebook and project diary.

## 9. Installation and Setup

Clone the repository:

```bash
git clone https://github.com/taniamadaan/HealthGuardian-AI.git
```

Move into the project directory:

```bash
cd HealthGuardian-AI
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## 10. How to Run

Start the Streamlit application:

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal to use the application.

## 11. Disclaimer
HealthGuardian AI is an educational and preliminary risk assessment project. It is not a medical diagnostic tool and should not replace professional medical advice. The displayed risk categories are application-defined and are not clinically validated.
