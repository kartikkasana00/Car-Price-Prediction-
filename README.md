# 🚗 Car Price Prediction Model

A Machine Learning project that predicts the selling price of a used car based on its specifications such as manufacturing year, fuel type, transmission, engine capacity, mileage, maximum power, owner type, and other features.

## 📌 Project Overview

The objective of this project is to build a regression model capable of estimating the selling price of a used car. The project covers the complete machine learning workflow, including data preprocessing, feature engineering, model training, evaluation, and deployment.

## ✨ Features

* Data preprocessing and cleaning
* Handling missing values
* Categorical feature encoding
* Feature scaling (where applicable)
* Random Forest Regressor model
* Model evaluation using regression metrics
* Interactive prediction through a Streamlit web application

## 🛠️ Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Matplotlib
* Streamlit
* Joblib

## 📂 Project Structure

```text
Car-Price-Prediction/
│── app.py
│── train_model.ipynb
│── car_price_model.pkl
│── feature_columns.pkl
│── requirements.txt
│── README.md
│── dataset/
```

## 📊 Machine Learning Workflow

1. Data Collection
2. Data Cleaning
3. Exploratory Data Analysis (EDA)
4. Feature Engineering
5. Data Preprocessing
6. Train-Test Split
7. Model Training
8. Model Evaluation
9. Model Saving
10. Streamlit Deployment

## 🤖 Model Used

**Random Forest Regressor**

Random Forest was selected because it performs well on nonlinear relationships, reduces overfitting through ensemble learning, and provides strong prediction accuracy for regression problems.

## 📈 Evaluation Metrics

The model was evaluated using:

* R² Score
* Mean Squared Error (MSE)
* Root Mean Squared Error (RMSE)

## 🚀 How to Run the Project

### Clone the repository

```bash
git clone https://github.com/kartikkasana00/Car-Price-Prediction.git
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the Streamlit application

```bash
streamlit run app.py
```

## 📌 Future Improvements

* Hyperparameter tuning
* Deploy on Streamlit Community Cloud
* Add more vehicle features
* Improve prediction accuracy using advanced ensemble models

## 👨‍💻 Author

**Kartik Kumar**

B.Tech (Artificial Intelligence)

## ⭐ Support

If you found this project useful, please give it a ⭐ on GitHub.
