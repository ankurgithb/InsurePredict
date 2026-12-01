InsurePredict – Medical Insurance Cost Prediction

InsurePredict is a machine learning web application that predicts estimated medical insurance charges based on user information such as age, sex, BMI, number of children, smoking habits, and residential region.

The project uses a Random Forest Regression model for prediction, FastAPI to serve the trained model through a REST API, and Streamlit to provide a simple and interactive user interface.

Features

* Predicts estimated medical insurance charges.
* Uses a trained Random Forest Regression model.
* FastAPI backend for handling prediction requests.
* Streamlit frontend for user interaction.
* Input validation and API error handling.
* Separate frontend and backend architecture.

Tech Stack

Machine Learning

* Python
* Pandas
* NumPy
* Scikit-learn

Backend

* FastAPI
* Uvicorn
* Pydantic

Frontend

* Streamlit
* Requests

Project Structure

api ML/
│
├── Backend/
│   ├── app.py
│   ├── model.pkl
│   ├── requirements.txt
│   └── myenv2/
│
├── Frontend/
│   ├── frontend.py
│   └── requirements.txt
│
└── README.md

How It Works

1. The user enters personal information through the Streamlit frontend.
2. The frontend collects the input and sends a POST request to the FastAPI backend.
3. FastAPI validates the incoming data.
4. The backend passes the input to the trained Random Forest Regression model.
5. The model predicts the estimated insurance charges.
6. The prediction is returned to the frontend and displayed to the user.

Installation and Setup

1. Clone the Repository

git clone <repository-url>
cd "api ML"

2. Set Up the Backend

Navigate to the Backend directory:

cd Backend

Create and activate a virtual environment:

python3 -m venv myenv
source myenv/bin/activate

Install the dependencies:

pip install -r requirements.txt

Start the FastAPI server:

uvicorn app:app --reload

The API will be available at:

http://127.0.0.1:8000

FastAPI interactive documentation:

http://127.0.0.1:8000/docs

3. Set Up the Frontend

Open a new terminal and navigate to the Frontend directory:

cd Frontend

Install the dependencies:

pip install -r requirements.txt

Run the Streamlit application:

streamlit run frontend.py

The frontend will open in your browser.

API Endpoint

Predict Insurance Charges

Endpoint:

POST /predict

Sample Request:

{
    "age": 30,
    "sex": "male",
    "bmi": 27.5,
    "children": 0,
    "smoker": "no",
    "region": "southwest"
}

Expected Response:

{
    "predicted_insurance_charges": 4500.50
}

The predicted value above is illustrative.

Model Information

The project uses a Random Forest Regression algorithm to estimate medical insurance charges.

The model takes the following features as input:

Feature	Description
Age	Age of the individual
Sex	Gender of the individual
BMI	Body Mass Index
Children	Number of dependent children
Smoker	Smoking status
Region	Residential region

The trained model is serialized and loaded by the FastAPI backend for making predictions.

Future Improvements

* Improve model performance through hyperparameter tuning.
* Add model evaluation metrics such as MAE, MSE, and R² score.
* Deploy the backend and frontend to cloud platforms.
* Add prediction history.
* Improve frontend visualizations.
* Implement automated testing for API endpoints.

Disclaimer

This application provides machine learning-based estimates for educational and demonstration purposes only. Predictions are not actual insurance quotes and should not be considered financial or medical advice.



GitHub: ankurgithb