# Application Programming Interface (API) for NexyGen Emission Forecasting

import pandas as pd

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import statsmodels.api as sm
from contextlib import asynccontextmanager
from typing import Literal

models = {}

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Load the pre-trained models when the application starts
    models["Scope 1"], models["Scope 2"] = load_model()
    yield
    models.clear()  # Clean up models when the application shuts down
    # Clean up resources if needed when the application shuts down

def load_model():
    # Load the pre-trained models for Scope 1 and Scope 2 emissions
    scope1_model = sm.load("scope1_model.pkl")
    scope2_model = sm.load("scope2_model.pkl")
    return scope1_model, scope2_model

app = FastAPI(
    title="NexyGen Emission Forecasting API",
    description="API for forecasting Scope 1 and Scope 2 emissions using pre-trained models for nexygen",
    version="0.0.1",
    lifespan=lifespan
)

# define a structure/validation for our request and response model

class ForecastRequest(BaseModel):
    # Define the input features required for forecasting
    emission_type: Literal["Scope 1", "Scope 2"]
    steps: int

class ForecastResponse(BaseModel):
    emission_type: str
    forecast: list[float]
    dates: list[str]

@app.get("/health")
def health():
    return {
        "status": "ok",
        "service": "NexyGen API"
    }


@app.post("/forecast", response_model=ForecastResponse)
def forecast_emissions(request: ForecastRequest):
    # Validate the request and select the appropriate model

    print(f"Received forecast request: {request.emission_type} for {request.steps} steps"   )
    if request.emission_type not in models:
        raise HTTPException(status_code=400, detail="Invalid emission type. Must be 'Scope 1' or 'Scope 2'.")

    model = models[request.emission_type]

    # Generate forecasts using the selected model
    forecast = model.forecast(steps=request.steps)
    
    # Create a list of future dates for the forecasted values
    # last_date = model.data.endog.index[-1]
    # future_dates = [str(last_date + pd.Timedelta(days=i)) for i in range(1, request.steps + 1)]

    return ForecastResponse(
        emission_type=request.emission_type,
        forecast=[ round(x, 2) for x in forecast.tolist() ],
        dates=forecast.index.astype(str).tolist()
    )