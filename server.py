from pathlib import Path
import joblib
import numpy as np
import pandas as pd
import uvicorn
from starlette.applications import Starlette
from starlette.responses import HTMLResponse, JSONResponse
from starlette.routing import Route


BASE_DIR = Path(__file__).resolve().parent

model = joblib.load(BASE_DIR / "model.pkl")
scaler = joblib.load(BASE_DIR / "scaler.pkl")
ohe = joblib.load(BASE_DIR / "encoder.pkl")
education_encoder = joblib.load(BASE_DIR / "education_encoder.pkl")

try:
    num_imp = joblib.load(BASE_DIR / "num_imputer.pkl")
except Exception:
    num_imp = None

try:
    cat_imp = joblib.load(BASE_DIR / "cat_imputer.pkl")
except Exception:
    cat_imp = None


def get_imputer_defaults():
    defaults = {
        "Age": 40,
        "Dependents": 1,
        "Existing_Loans": 2,
        "Collateral_Value": 24803.0,
        "Marital_Status": "Married",
        "Loan_Purpose": "Business",
        "Property_Area": "Urban",
        "Education_Level": "Graduate",
        "Gender": "Male",
        "Employer_Category": "Private",
    }
    if num_imp is not None and hasattr(num_imp, "feature_names_in_"):
        num_map = dict(zip(num_imp.feature_names_in_, num_imp.statistics_))
        if "Age" in num_map:
            defaults["Age"] = int(round(float(num_map["Age"])))
        if "Dependents" in num_map:
            defaults["Dependents"] = int(round(float(num_map["Dependents"])))
        if "Existing_Loans" in num_map:
            defaults["Existing_Loans"] = int(round(float(num_map["Existing_Loans"])))
        if "Collateral_Value" in num_map:
            defaults["Collateral_Value"] = round(float(num_map["Collateral_Value"]), 2)
    if cat_imp is not None and hasattr(cat_imp, "feature_names_in_"):
        cat_map = dict(zip(cat_imp.feature_names_in_, cat_imp.statistics_))
        for col in [
            "Marital_Status",
            "Loan_Purpose",
            "Property_Area",
            "Education_Level",
            "Gender",
            "Employer_Category",
        ]:
            if col in cat_map:
                defaults[col] = str(cat_map[col])
    return defaults


DEFAULTS = get_imputer_defaults()


async def homepage(request):
    html_content = (BASE_DIR / "index.html").read_text(encoding="utf-8")
    return HTMLResponse(html_content)


async def defaults_endpoint(request):
    return JSONResponse(DEFAULTS)


async def predict_endpoint(request):
    try:
        data = await request.json()

        applicant_income = float(data["applicant_income"])
        coapplicant_income = float(data["coapplicant_income"])
        savings = float(data["savings"])
        loan_amount = float(data["loan_amount"])
        credit_score = float(data["credit_score"])
        dti_ratio = float(data["dti_ratio"])
        loan_term = float(data["loan_term"])
        employment_status = str(data["employment_status"])

        age = float(data.get("age", DEFAULTS["Age"]))
        dependents = float(data.get("dependents", DEFAULTS["Dependents"]))
        existing_loans = float(data.get("existing_loans", DEFAULTS["Existing_Loans"]))
        collateral_value = float(data.get("collateral_value", DEFAULTS["Collateral_Value"]))
        gender = str(data.get("gender", DEFAULTS["Gender"]))
        marital_status = str(data.get("marital_status", DEFAULTS["Marital_Status"]))
        education_level = str(data.get("education_level", DEFAULTS["Education_Level"]))
        loan_purpose = str(data.get("loan_purpose", DEFAULTS["Loan_Purpose"]))
        property_area = str(data.get("property_area", DEFAULTS["Property_Area"]))
        employer_category = str(data.get("employer_category", DEFAULTS["Employer_Category"]))

        input_df = pd.DataFrame({
            "Applicant_Income": [applicant_income],
            "Coapplicant_Income": [coapplicant_income],
            "Employment_Status": [employment_status],
            "Age": [age],
            "Marital_Status": [marital_status],
            "Dependents": [dependents],
            "Credit_Score": [credit_score],
            "Existing_Loans": [existing_loans],
            "DTI_Ratio": [dti_ratio],
            "Savings": [savings],
            "Collateral_Value": [collateral_value],
            "Loan_Amount": [loan_amount],
            "Loan_Term": [loan_term],
            "Loan_Purpose": [loan_purpose],
            "Property_Area": [property_area],
            "Education_Level": [education_level],
            "Gender": [gender],
            "Employer_Category": [employer_category],
        })

        input_df["Education_Level"] = education_encoder.transform(
            input_df["Education_Level"]
        )

        categorical_columns = [
            "Employment_Status",
            "Marital_Status",
            "Loan_Purpose",
            "Property_Area",
            "Gender",
            "Employer_Category",
        ]
        encoded = ohe.transform(input_df[categorical_columns])
        encoded_df = pd.DataFrame(
            encoded,
            columns=ohe.get_feature_names_out(categorical_columns),
            index=input_df.index,
        )
        input_df = pd.concat(
            [input_df.drop(columns=categorical_columns), encoded_df],
            axis=1,
        )

        input_df["DTI_Ratio_sq"] = input_df["DTI_Ratio"] ** 2
        input_df["Credit_Score_sq"] = input_df["Credit_Score"] ** 2
        input_df["Applicant_Income_log"] = np.log1p(input_df["Applicant_Income"])

        if hasattr(scaler, "feature_names_in_"):
            expected_features = list(scaler.feature_names_in_)
            input_df = input_df[expected_features]

        input_scaled = scaler.transform(input_df)
        prediction = int(model.predict(input_scaled)[0])
        probabilities = model.predict_proba(input_scaled)[0]

        if prediction == 1:
            idx = list(model.classes_).index(1)
            prob = float(probabilities[idx] * 100)
            if prob >= 80:
                risk = "Low Risk"
                risk_tier = "low"
            elif prob >= 60:
                risk = "Moderate"
                risk_tier = "mod"
            else:
                risk = "Higher Risk"
                risk_tier = "high"
        else:
            idx = list(model.classes_).index(0)
            prob = float(probabilities[idx] * 100)
            if prob >= 80:
                risk = "High Risk"
                risk_tier = "high"
            elif prob >= 60:
                risk = "Moderate"
                risk_tier = "mod"
            else:
                risk = "Lower Risk"
                risk_tier = "low"

        return JSONResponse({
            "approved": prediction == 1,
            "probability": round(prob, 2),
            "risk_label": risk,
            "risk_tier": risk_tier,
        })
    except Exception as exc:
        return JSONResponse({"error": str(exc)}, status_code=400)


app = Starlette(
    routes=[
        Route("/", homepage, methods=["GET"]),
        Route("/api/defaults", defaults_endpoint, methods=["GET"]),
        Route("/api/predict", predict_endpoint, methods=["POST"]),
    ]
)

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)