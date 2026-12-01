from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import Literal, Annotated
import pickle
import pandas as pd


with open('model.pkl', 'rb') as f:
    model = pickle.load(f)


app = FastAPI(
    title="Medical Insurance Prediction API",
    description="API to predict medical insurance charges using Random Forest Regression",
    version="1.0"
)



class UserInput(BaseModel):

    age: Annotated[int, Field(..., gt=0, lt=120, description="Age of the user")]
    sex: Literal['male', 'female']
    bmi: Annotated[float, Field(..., gt=0, lt=100, description="BMI of the user")]
    children: Annotated[int, Field(..., ge=0, le=20, description="Number of children")]
    smoker: Literal['yes', 'no']
    region: Literal['southwest', 'southeast', 'northwest', 'northeast']


@app.get("/")
def home():
    return {
        "message": "Medical Insurance Prediction API is running!"
    }

@app.get("/about")
def about():
    return {
        "message": "This API predicts medical insurance charges."
    }

@app.post("/predict")
def predict_charges(data: UserInput):

    
    input_data = pd.DataFrame([{
        'age': data.age,
        'sex': data.sex,
        'bmi': data.bmi,
        'children': data.children,
        'smoker': data.smoker,
        'region': data.region
    }])

    prediction = model.predict(input_data)[0]

    return {
        "predicted_insurance_charges": round(float(prediction), 2)
    }