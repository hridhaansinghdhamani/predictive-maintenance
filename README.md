\# ⚙️ Predictive Maintenance System using Machine Learning



An end-to-end Machine Learning project that predicts machine failure using industrial sensor data. This project follows a production-style ML pipeline architecture with data ingestion, validation, transformation, model training, prediction pipeline, and an interactive Streamlit dashboard.



\---



\## 📌 Project Overview



Predictive maintenance helps industries reduce machine downtime, maintenance costs, and unexpected equipment failures by predicting failures before they occur.



This project uses machine sensor parameters to classify whether a machine is likely to fail or operate normally.



The complete ML workflow includes:



\- Data Ingestion

\- Data Validation

\- Data Transformation

\- Feature Engineering

\- Model Training

\- Model Saving

\- Prediction Pipeline

\- Streamlit Web Application



\---



\## 🎯 Problem Statement



Industrial machines continuously generate sensor data. Unexpected machine failures can lead to:



\- Production loss

\- Increased maintenance cost

\- Equipment damage

\- Operational downtime



The objective of this project is to build an ML-based predictive maintenance system that predicts possible machine failures using sensor parameters.



\---



\# 📊 Dataset



\## AI4I 2020 Predictive Maintenance Dataset



The dataset contains industrial machine sensor readings.



\### Features



\- Machine Type

\- Air Temperature \[K]

\- Process Temperature \[K]

\- Rotational Speed \[rpm]

\- Torque \[Nm]

\- Tool Wear \[min]



\### Target Variable





Machine failure





\---



\# 🏗️ Machine Learning Pipeline Architecture





Raw Dataset

|

↓

Data Ingestion

|

↓

Data Validation

|

↓

Data Transformation

|

↓

Model Training

|

↓

Model Saving

|

↓

Prediction Pipeline

|

↓

Streamlit Dashboard





\---



\# 🛠️ Technologies Used



\## Programming Language



\- Python



\## Data Processing



\- Pandas

\- NumPy



\## Machine Learning



\- Scikit-learn



\## Models



\- Logistic Regression

\- Random Forest

\- Gradient Boosting



\## Deployment



\- Streamlit



\## Tools



\- Git

\- Virtual Environment



\---



\# 📂 Project Structure





predictive-maintenance/



│

├── app.py

├── main.py

├── predict.py

├── requirements.txt

├── README.md

│

├── src/

│ │

│ ├── components/

│ │ ├── data\_ingestion.py

│ │ ├── data\_validation.py

│ │ ├── data\_transformation.py

│ │ └── model\_trainer.py

│ │

│ ├── pipeline/

│ │ ├── stage\_01\_data\_ingestion.py

│ │ ├── stage\_02\_data\_validation.py

│ │ ├── stage\_03\_data\_transformation.py

│ │ ├── stage\_04\_model\_trainer.py

│ │ └── prediction\_pipeline.py

│ │

│ ├── config/

│ ├── constants/

│ ├── entity/

│ └── utils/

│

├── artifacts/

│

└── data/





\---



\# ⚙️ Installation



\## Clone Repository



```bash

git clone <repository-url>

Create Virtual Environment

python -m venv venv

Activate Environment



Windows:



venv\\Scripts\\activate

Install Dependencies

pip install -r requirements.txt

🚀 Running the Project

1\. Train Machine Learning Pipeline

python main.py



This performs:



Data Ingestion

Data Validation

Data Transformation

Model Training

Model Saving

2\. Run Prediction

python predict.py



Example output:



Prediction: No Machine Failure ✅

3\. Launch Streamlit Dashboard

streamlit run app.py

🖥️ Application Features



The Streamlit dashboard provides:



✅ Machine sensor input interface

✅ Machine failure prediction

✅ Failure probability score

✅ Interactive ML prediction system



📈 Model Workflow

Input Sensor Data

z

&#x20;       ↓



Data Preprocessing



&#x20;       ↓



Machine Learning Model



&#x20;       ↓



Failure Prediction



&#x20;       ↓



Risk Probability Output

🔮 Future Improvements

Cloud deployment

Real-time IoT sensor integration

Model monitoring system

Automated model retraining

MLOps pipeline implementation

Real-time predictive maintenance alerts

👨‍💻 Author

Hridhaan Singh Dhamani



Machine Learning | Data Science | Bioinformatics



⭐ Project Status



Completed ✅



A production-style End-to-End Predictive Maintenance Machine Learning Pipeline.

