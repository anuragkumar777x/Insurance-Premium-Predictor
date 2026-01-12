from fastapi import FastAPI
from pydantic import BaseModel, Field, computed_field, field_validator
from typing import Literal, Annotated, Optional
from fastapi.responses import JSONResponse
import pickle
import pandas as pd
from schema.user_input import UserInput
from model.predict import predict_output, MODEL_VERSION

app = FastAPI()


@app.get('/')
def view():
  return {"message":"welcome to the Insurance Category Predictor"}



@app.get('/health')
def health_check():
  return{
    'status' : 'OK',
    'Version' : MODEL_VERSION
  }



@app.post('/predict')
def predict_premium(user_input: UserInput):

  features = {
    'bmi': user_input.bmi,
    'age_group': user_input.age_group,
    'lifestyle_risk': user_input.lifestyle_risk,
    'city_tier': user_input.city_tier,
    'income_lpa': user_input.income_lpa,
    'occupation': user_input.occupation
  }

  try:
    prediction = predict_output(features)
    return JSONResponse(status_code= 200, content={"predicted_category": prediction})
  except Exception as e:
     return JSONResponse(status_code=500, content=str(e))





  



