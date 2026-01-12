import pickle
import pandas as pd

MODEL_VERSION = "1.0.0"

model = None

def load_model():
    global model
    if model is None:
        with open("model/model.pkl", "rb") as f:
            model = pickle.load(f)

def predict_output(user_input: dict):
    load_model()
    input_df = pd.DataFrame([user_input])
    return model.predict(input_df)[0]