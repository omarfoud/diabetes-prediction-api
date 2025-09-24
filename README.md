# 🩺 Diabetes Prediction API (FastAPI)

This project exposes a **REST API** built with **FastAPI** to predict whether a person has diabetes using a pre-trained ML model.

---

## 📂 Project Structure

├── deploy_diabates_api.py # Main API script
├── diabetes_model.sav # Pickled trained model (must be present in project directory)
├── test.py # Client script to test the API
├── requirements.txt # Dependencies
└── README.md # Project documentation

---

## ⚙️ Requirements

Install dependencies using:

```bash
pip install -r requirements.txt

🚀 How to Run

Clone the repository:

git clone https://github.com/omarfoud/diabetes-prediction-api.git
cd diabetes-prediction-api

Place the diabetes_model.sav file in the project folder.

(Update the file path inside deploy_diabates_api.py if needed.)

Start the FastAPI server:

uvicorn deploy_diabates_api:app --reload

Test the API:

Open your browser and go to:

http://127.0.0.1:8000/docs

You can send POST requests via the interactive Swagger UI.

Or run the provided test.py script:

python test.py

🔬 Request & Response Format

Example Request (JSON)
{
  "Pregnancies": 1,
  "Glucose": 120,
  "BloodPressure": 80,
  "SkinThickness": 25,
  "Insulin": 100,
  "BMI": 25,
  "DiabetesPedigreeFunction": 0.5,
  "Age": 30
}

Example Response

{
  "prediction": "The person does not have diabetes"
}

🧠 Tech Stack

Backend: FastAPI

Model: Pre-trained Diabetes Classifier (pickled with pickle)

Testing: requests for sending POST requests

🌐 API Docs
FastAPI provides interactive documentation automatically:

Swagger UI: http://127.0.0.1:8000/docs

ReDoc: http://127.0.0.1:8000/redoc

🤝 Contribution

Contributions are welcome! Open an issue or submit a pull request to improve the project.