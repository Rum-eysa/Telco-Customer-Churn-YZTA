from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import joblib
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

model = joblib.load("best_model.pkl")
feature_columns = joblib.load("feature_columns.pkl")


class CustomerData(BaseModel):
    gender: str
    SeniorCitizen: int
    Partner: str
    Dependents: str
    tenure: int
    PhoneService: str
    MultipleLines: str
    InternetService: str
    OnlineSecurity: str
    OnlineBackup: str
    DeviceProtection: str
    TechSupport: str
    StreamingTV: str
    StreamingMovies: str
    Contract: str
    PaperlessBilling: str
    PaymentMethod: str
    MonthlyCharges: float
    TotalCharges: float


@app.get("/")
def home():
    return {"message": "Customer Churn API is running"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/predict")
def predict(data: CustomerData):
    input_data = pd.DataFrame([data.dict()])

    input_data["is_new_customer"] = (input_data["tenure"] < 12).astype(int)
    input_data["is_month_to_month"] = (
        input_data["Contract"] == "Month-to-month"
    ).astype(int)
    input_data["is_electronic_check"] = (
        input_data["PaymentMethod"] == "Electronic check"
    ).astype(int)
    input_data["is_auto_payment"] = input_data["PaymentMethod"].isin([
        "Bank transfer (automatic)",
        "Credit card (automatic)"
    ]).astype(int)

    input_data["high_monthly_charge"] = (
        input_data["MonthlyCharges"] > 80
    ).astype(int)

    services = [
        "OnlineSecurity",
        "OnlineBackup",
        "DeviceProtection",
        "TechSupport",
        "StreamingTV",
        "StreamingMovies"
    ]

    input_data["service_count"] = input_data[services].eq("Yes").sum(axis=1)

    input_data = pd.get_dummies(input_data)

    input_data = input_data.reindex(columns=feature_columns, fill_value=0)

    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0][1]

    return {
        "prediction": "Yes" if prediction == 1 else "No",
        "probability": round(float(probability), 3)
    }

@app.get("/ui")
def ui():
    return FileResponse("index.html")