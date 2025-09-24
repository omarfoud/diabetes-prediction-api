from fastapi import FastAPI
from pydantic import BaseModel
import pickle
import json


app = FastAPI()

class RequestBody(BaseModel):
    Pregnancies: int
    Glucose: int
    BloodPressure: int
    SkinThickness: int
    Insulin: int
    BMI: float
    DiabetesPedigreeFunction: float
    Age: int


diabetes_model = pickle.load(open(r"C:\Users\2bo3isha\Desktop\ml\sav_models\diabetes_model.sav", 'rb'))

@app.post('/predict')
def predict(data: RequestBody):
    data = data.json()
    data = json.loads(data)
    Pregnancies = data['Pregnancies']
    Glucose = data['Glucose']
    BloodPressure = data['BloodPressure']
    SkinThickness = data['SkinThickness']
    Insulin = data['Insulin']
    BMI = data['BMI']
    DiabetesPedigreeFunction = data['DiabetesPedigreeFunction']
    Age = data['Age']
    prediction = diabetes_model.predict([[Pregnancies, Glucose, BloodPressure, SkinThickness, Insulin, BMI, DiabetesPedigreeFunction, Age]])
    if prediction[0] == 1:
        return {'prediction': 'The person has diabetes'}
    else:
        return {'prediction': 'The person does not have diabetes'}


if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
