# 🏦 CreditWise AI — Loan Approval Prediction System

## 📌 Overview
**CreditWise AI** is an end-to-end Machine Learning web application that predicts whether a loan application is likely to be approved based on an applicant's financial, credit, and demographic profile. It also calculates approval/non-approval probability and assigns a risk tier (**Low Risk**, **Moderate**, or **High Risk**).

Originally prototyped with **Streamlit (`app.py`)**, the production system now runs on a fast **Starlette + Uvicorn (`server.py`)** backend serving a responsive **Light/Dark HTML/CSS/JS frontend (`index.html`)**, deployed on **Render**.

---

## 🛠️ Tech Stack
- **Language:** Python 3
- **Data Analysis & ML:** Pandas, NumPy, Scikit-learn, Matplotlib, Seaborn
- **Model Serialization:** Joblib (`.pkl` artifacts)
- **Backend API:** Starlette, Uvicorn (ASGI server)
- **Frontend:** HTML5, CSS3 (Responsive Light/Dark UI), Vanilla JavaScript (`Fetch API`)
- **Legacy Prototype:** Streamlit (`app.py`)
- **Deployment:** Render

---

## 🔄 Machine Learning Workflow
1. **Data Loading:** Loaded `loan_approval_data.csv` (1,000 rows, 20 columns).
2. **Data Understanding & EDA:** Analyzed class distribution (`70.2% No` / `29.8% Yes`), missing values (50 nulls per column), boxplots, histograms, and correlation heatmap (`code.ipynb`).
3. **Missing Value Imputation:**
   - Numerical columns → `SimpleImputer(strategy="mean")` (`num_imputer.pkl`)
   - Categorical columns → `SimpleImputer(strategy="most_frequent")` (`cat_imputer.pkl`)
4. **Feature Encoding:**
   - `Education_Level` & `Loan_Approved` → `LabelEncoder` (`education_encoder.pkl`)
   - Nominal categories (`Employment_Status`, `Marital_Status`, `Loan_Purpose`, `Property_Area`, `Gender`, `Employer_Category`) → `OneHotEncoder(drop="first", handle_unknown="ignore")` (`encoder.pkl`)
5. **Feature Engineering:** Created non-linear features `DTI_Ratio_sq` (`DTI_Ratio²`) and `Credit_Score_sq` (`Credit_Score²`).
6. **Train-Test Split & Scaling:** 80/20 split (`random_state=42`) followed by `StandardScaler` (`scaler.pkl`).
7. **Model Training & Comparison:** Evaluated Logistic Regression, KNN (`k=7`), and Gaussian Naive Bayes.
8. **Model Selection:** Selected **Gaussian Naive Bayes (`model.pkl`)** for achieving the highest **Precision (81.13%)**, minimizing costly false positives (approving risky loans).
9. **Production Serving & Deployment:** Exported all 6 `.pkl` artifacts via `train_model.py`, served through `server.py` (`/api/defaults`, `/api/predict`), and deployed on Render.

---

## 🤖 Model Performance Comparison (After Feature Engineering)

| Model | Precision | Recall | Accuracy | F1 Score |
| :--- | :---: | :---: | :---: | :---: |
| Logistic Regression | 78.46% | 83.61% | 88.00% | 80.95% |
| K-Nearest Neighbors (`k=7`) | 64.58% | 50.82% | 76.50% | 56.88% |
| **Gaussian Naive Bayes (Selected)** | **81.13%** | **70.49%** | **86.00%** | **75.44%** |

---

## 📂 Project Structure
```text
├── code.ipynb               # EDA, visualization, model experimentation & comparison
├── train_model.py           # End-to-end training script that exports all 6 .pkl files
├── server.py                # Production ASGI backend (Starlette + Uvicorn)
├── index.html               # Responsive Light/Dark frontend UI
├── app.py                   # Legacy Streamlit prototype
├── loan_approval_data.csv   # Raw training dataset (1,000 rows x 20 columns)
├── model.pkl                # Trained Gaussian Naive Bayes model
├── scaler.pkl               # Fitted StandardScaler
├── encoder.pkl              # Fitted OneHotEncoder
├── education_encoder.pkl    # Fitted LabelEncoder for Education_Level
├── num_imputer.pkl          # Fitted SimpleImputer (mean) for numerical defaults
├── cat_imputer.pkl          # Fitted SimpleImputer (most_frequent) for categorical defaults
├── requirements.txt         # Python dependencies
└── .gitignore               # Ignored files (venv, __pycache__, etc.)