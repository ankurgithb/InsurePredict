InsurePredict – Medical Insurance Cost Prediction

An end-to-end Machine Learning project that predicts medical insurance charges based on personal and lifestyle information.

This project started as an attempt to build and deploy a Machine Learning model and turned into my first hands-on experience with Docker, containerization, and AWS EC2 deployment.

Live Demo

* Live Application: http://16.176.136.147
* FastAPI Documentation: http://16.176.136.147:8000/docs
* Prediction API: http://16.176.136.147:8000/predict

Project Overview

InsurePredict predicts medical insurance charges using information such as:

* Age
* Gender
* BMI
* Number of children
* Smoking status
* Residential region

I trained a Random Forest Regression model and integrated it with a FastAPI backend. I also built a Streamlit frontend to allow users to interact with the model through a simple interface.

Tech Stack

Technology	Purpose
Python	Core programming language
Pandas & NumPy	Data processing
Scikit-learn	Machine Learning and model training
Random Forest Regressor	Prediction model
FastAPI	Backend API development
Streamlit	Frontend development
Docker	Containerization
Docker Compose	Managing multiple containers
AWS EC2	Cloud deployment

What I Learned

This project was an important learning experience because I got to work on different stages of an ML application, from model development to deployment.

1. Machine Learning

* Loading and exploring a real-world dataset.
* Understanding features and target variables.
* Handling categorical and numerical features.
* Using ColumnTransformer and OneHotEncoder for preprocessing.
* Building a Machine Learning pipeline.
* Training a Random Forest Regressor.
* Evaluating the model using MAE, RMSE, and R² score.
* Saving and loading trained models using Joblib.

2. FastAPI – Backend Development

This was my introduction to building APIs for Machine Learning models.

I learned:

* How to create APIs using FastAPI.
* How to define API endpoints.
* How to accept user input through request bodies.
* How to use Pydantic models for input validation.
* How to load a previously trained ML model into an API.
* How to connect the API with a frontend application.
* How to test endpoints using Swagger UI (/docs).

One important takeaway was understanding how a trained ML model can be exposed as a service instead of being restricted to a Python notebook or script.

3. Streamlit – Frontend Development

I used Streamlit to create a simple interface for users to enter their information and receive predicted insurance charges.

I learned:

* Creating interactive web applications using Python.
* Collecting user inputs through Streamlit widgets.
* Sending HTTP requests to a FastAPI backend.
* Handling API responses.
* Connecting frontend and backend services.

4. Docker – My First Experience with Containerization

This was my first practical introduction to Docker, and probably one of the most valuable parts of this project.

Before this project, I understood the basic idea of Docker but had never containerized and deployed a complete application myself.

I learned:

* What containers are and why they are useful.
* The difference between Docker images and containers.
* Writing Dockerfiles for Python applications.
* Using requirements.txt to install dependencies inside containers.
* Building custom Docker images.
* Running containers and mapping ports.
* Understanding container networking.
* Using Docker Compose to manage multiple services.
* Connecting a frontend container to a backend container.

I containerized the FastAPI backend and Streamlit frontend separately.

This helped me understand how different components of an application can run independently while communicating with each other.

One important lesson: Understanding container networking was particularly interesting. The frontend container needed to communicate with the backend using its Docker network name rather than localhost.

5. AWS EC2 – My First Cloud Deployment

This project was also my first hands-on experience with AWS.

I used an EC2 instance to deploy my Dockerized application and make it accessible over the internet.

I learned:

* What cloud computing is and why it is useful.
* What an EC2 instance is.
* Connecting to a remote Linux machine using SSH.
* Working with a remote Ubuntu environment.
* Installing and running Docker on an EC2 instance.
* Pulling Docker images from Docker Hub.
* Running multiple containers on a cloud server.
* Understanding public and private IP addresses.
* Configuring AWS Security Groups.
* Opening inbound ports to make services publicly accessible.

The most interesting part was seeing my locally developed application running on a remote server and accessing it through a public IP address.

It gave me a practical understanding of how applications are deployed and made available to users.

Application Architecture

The application follows a simple three-part architecture:

             User
               |
               v
       Streamlit Frontend
          (Port 80)
               |
               v
          FastAPI Backend
          (Port 8000)
               |
               v
       Pretrained ML Model
       (Random Forest)
               |
               v
       Predicted Insurance
              Charges

Docker Deployment Architecture

I used separate Docker containers for the frontend and backend.

             AWS EC2 Instance
                    |
             Docker Network
                    |
          ---------------------
          |                   |
          v                   v
    Frontend Container   Backend Container
       Streamlit             FastAPI
        Port 80              Port 8000
          |                   |
          |-------------------|
              API Requests

Docker Compose is used to manage both services.

Project Structure

InsurePredict/
│
├── Backend/
│   ├── app.py
│   ├── main.py
│   ├── medical_insurance.csv
│   ├── model.pkl
│   ├── Dockerfile
│   ├── .dockerignore
│   └── requirements.txt
│
├── Frontend/
│   ├── frontend.py
│   ├── Dockerfile
│   ├── .dockerignore
│   └── requirements.txt
│
├── docker-compose.yml
├── .gitignore
└── README.md

Running the Project Locally

Prerequisites

* Python
* Docker Desktop
* Docker Compose

Using Docker Compose

Clone the repository:

git clone https://github.com/ankurgithb/InsurePredict.git

Navigate into the project:

cd InsurePredict

Build and start both services:

docker compose up --build

Access the applications:

* Frontend: http://localhost
* Backend API: http://localhost:8000
* Swagger Documentation: http://localhost:8000/docs

To stop the containers:

docker compose down

Key Takeaways

This project helped me connect concepts that I had previously learned separately.

My biggest takeaways were:

1. A Machine Learning model is only one part of a complete ML application.
2. FastAPI makes it possible to expose ML models through APIs.
3. A frontend and backend can run as independent services.
4. Docker makes applications easier to package and deploy consistently.
5. Docker networking allows independent containers to communicate.
6. AWS EC2 provides a way to run applications on remote cloud infrastructure.

Most importantly, this was my first real experience taking a Machine Learning project beyond local development and deploying it as an application accessible over the internet.

It wasn’t just about building a prediction model; it was about understanding how different technologies work together to build and deploy a complete application.

Future Improvements

* Configure a custom domain.
* Set up HTTPS using SSL/TLS.
* Implement automated deployment using CI/CD.
* Improve application monitoring and logging.
* Explore AWS services for more scalable deployments.

⸻

Built as a learning project while exploring Machine Learning, Backend Development, Docker, and Cloud Deployment.
