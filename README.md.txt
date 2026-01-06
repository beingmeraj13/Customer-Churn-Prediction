📌 Customer Churn Prediction System

   🔍 Project Overview

Customer churn is a critical business problem for subscription-based companies.
This project builds an   end-to-end Machine Learning system   to predict whether a customer is likely to churn based on demographic and service usage data.

The project covers the   complete ML lifecycle   — from data preprocessing and model training to deployment using a Flask web application.

---

   🎯 Objectives

  Understand customer behavior using exploratory data analysis (EDA)
  Build a reusable and production-ready data preprocessing pipeline
  Train and evaluate a machine learning model for churn prediction
  Deploy the trained model using Flask for real-time predictions

---

   🧠 Machine Learning Pipeline

1.   Data Collection  

     Telco Customer Churn dataset

2.   Data Preprocessing  

     Handle missing values
     Convert text-based numeric columns
     Encode categorical variables
     Remove irrelevant identifiers

3.   Exploratory Data Analysis (EDA)  

     Understand feature distributions
     Analyze churn vs non-churn patterns

4.   Model Training  

     Train-test split
     Random Forest Classifier
     Handle class imbalance

5.   Model Evaluation  

     Accuracy
     ROC-AUC score

6.   Model Deployment  

     Flask-based web application
     Real-time churn prediction

---

   📊 Dataset Information

    Dataset:   Telco Customer Churn
    Target Variable:   `Churn` (Yes / No)
    Features Include:  

    Customer demographics (gender, senior citizen)
    Account information (contract type, tenure)
    Billing information (monthly & total charges)
    Services subscribed

---

   ⚙️ Technologies Used

    Programming Language:   Python
    Data Analysis:   Pandas, NumPy
    Visualization:   Matplotlib, Seaborn
    Machine Learning:   Scikit-learn
    Web Framework:   Flask
    Deployment:   Local Flask server

---

   📈 Model Performance

| Metric   | Score      |
| -------- | ---------- |
| Accuracy | ~79–82%    |
| ROC-AUC  | ~0.70–0.80 |

> ROC-AUC was prioritized due to class imbalance in churn data.

---

   🌐 Web Application

  User-friendly HTML form
  Accepts customer details
  Displays churn prediction instantly
  Uses the   same preprocessing logic   as training to avoid data leakage

---

   📁 Project Structure

```
customer-churn-prediction/
│
├── app.py                    Flask application
├── model.pkl                 Trained ML model
├── requirements.txt          Project dependencies
├── README.md                 Project documentation
│
├── data/
│   └── raw_data.csv
│
├── notebooks/
│   ├── 01_EDA.ipynb
│   └── 02_Model_Training.ipynb
│
├── src/
│   ├── __init__.py
│   └── preprocess.py         Reusable preprocessing logic
│
└── templates/
    └── index.html             Web UI
```

---

   🚀 How to Run the Project Locally

    1️⃣ Clone the Repository

```bash
git clone https://github.com/yourusername/customer-churn-prediction.git
cd customer-churn-prediction
```

    2️⃣ Create & Activate Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate     Windows
```

    3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

    4️⃣ Train the Model

```bash
python notebooks/02_Model_Training.ipynb
```

    5️⃣ Run Flask App

```bash
python app.py
```

Open browser:

```
http://127.0.0.1:5000
```

---

   🧪 Key Learnings

  End-to-end ML pipeline design
  Handling categorical data effectively
  Importance of reusable preprocessing
  Model evaluation for imbalanced datasets
  Integrating ML models into web applications

---

   🔮 Future Enhancements

  Hyperparameter tuning
  Add prediction confidence score
  Improve UI using Bootstrap
  Dockerize the application
  Deploy on cloud (Render / Railway / AWS)

---

   👨‍💻 Author

Mohammed Merajuddin  
B.E. Artificial Intelligence & Data Science
Final Year Student

🔗 GitHub: https://github.com/beingmeraj13
🔗 LinkedIn: https://www.linkedin.com/in/meraj-mohammed

---

   ⭐ If you like this project

Give it a   star ⭐   — it motivates me and helps others find it!


