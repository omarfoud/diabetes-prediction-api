import requests
import json

url = 'http://127.0.0.1:8000/predict'
data = {'Pregnancies': 1, 'Glucose': 120, 'BloodPressure': 80, 'SkinThickness': 25, 'Insulin': 100, 'BMI': 25, 'DiabetesPedigreeFunction': 0.5, 'Age': 30}
data = json.dumps(data)
response = requests.post(url, data=data)
print(response.json())
