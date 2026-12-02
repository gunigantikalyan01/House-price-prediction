# 🏡 House Price Prediction Using Machine Learning

## 📌 Project Overview

The **House Price Prediction** project uses Machine Learning to predict the estimated price of a house based on different property characteristics.

This project uses the **Linear Regression Algorithm** to analyze housing data and predict house prices based on important features such as bedrooms, bathrooms, living area, lot size, floors, waterfront availability, house condition, construction year, renovation year, and city.

The main objective is to build a Machine Learning model that helps estimate house prices using historical housing data.

## 🎯 Project Objectives

- Analyze housing data using Python.
- Perform data preprocessing and feature selection.
- Convert categorical data into numerical values.
- Train a Linear Regression model.
- Predict house prices using input features.
- Evaluate the model's performance.

## 📂 Project Structure

```text
House-Price-Prediction/
│
├── house_price_prediction(1).csv
├── house_price_predictions.pkl
├── House_Price_Prediction.ipynb
├── README.md
└── requirements.txt
```

## 📊 Dataset Information

The dataset contains **4,600 records and 15 columns**.

| Feature | Description |
|---|---|
| price | House selling price (target) |
| bedrooms | Number of bedrooms |
| bathrooms | Number of bathrooms |
| sqft_living | Living area in square feet |
| sqft_lot | Total lot area |
| floors | Number of floors |
| waterfront | Waterfront availability |
| view | View rating |
| condition | House condition |
| sqft_above | Area above ground |
| sqft_basement | Basement area |
| yr_built | Year of construction |
| yr_renovated | Year of renovation |
| city | City where the house is located |
| country | Country of the property |

**Target Variable:** `price`

**Input Features:** 13 features used by the saved model.

Note: The `country` column is present in the dataset but is not included in the saved model's input features.

## 🧠 Machine Learning Algorithm

### Linear Regression

Linear Regression is a supervised Machine Learning algorithm used to predict continuous numerical values.

In this project, Linear Regression is used to predict house prices based on the relationship between property features and their selling prices.

The model learns from historical housing data and estimates the price of a new house.

## 🛠️ Technologies Used

- **Python** – Programming language
- **Pandas** – Data manipulation
- **NumPy** – Numerical operations
- **Matplotlib** – Data visualization
- **Seaborn** – Statistical visualization
- **Scikit-learn** – Machine Learning
- **Joblib / Pickle** – Model serialization
- **Google Colab / Jupyter Notebook** – Development environment

## ⚙️ Project Workflow

1. Import the required Python libraries.
2. Load the housing dataset.
3. Perform Exploratory Data Analysis (EDA).
4. Check missing values and duplicate records.
5. Perform categorical data encoding.
6. Separate input features and target variable.
7. Split the dataset into training and testing data.
8. Train the Linear Regression model.
9. Evaluate model performance.
10. Save the trained model using Joblib.
11. Use the saved model to predict house prices.

## 📦 Installation

Clone this repository:

```bash
git clone https://github.com/your-username/House-Price-Prediction.git
```

Navigate to the project directory:

```bash
cd House-Price-Prediction
```

Install the required libraries:

```bash
pip install -r requirements.txt
```

## 🚀 Model Usage

Load the saved Machine Learning model using Joblib:

```python
import joblib

# Load the trained model
model = joblib.load("house_price_predictions.pkl")

print("House Price Prediction Model Loaded Successfully!")
```

The model expects 13 input features in the following order:

```python
features = [
    "bedrooms",
    "bathrooms",
    "sqft_living",
    "sqft_lot",
    "floors",
    "waterfront",
    "view",
    "condition",
    "sqft_above",
    "sqft_basement",
    "yr_built",
    "yr_renovated",
    "city"
]
```

**Important:** The city column must be converted into numerical values using exactly the same encoding and mapping used during model training. The original city-to-number mapping is not included in the uploaded model or dataset, so it must be recovered from the training notebook or preprocessing code before making predictions.

## 💡 Example Applications

- Real estate price estimation.
- Property investment analysis.
- Housing market analysis.
- Estimated property valuation.
- Real estate recommendation applications.

## 🔮 Future Improvements

- Develop a user-friendly web application using Flask.
- Improve prediction accuracy through feature engineering.
- Compare Linear Regression with other regression algorithms.
- Add interactive data visualizations.
- Deploy the model using cloud platforms.
- Build a responsive frontend using HTML and CSS.

## 👨‍💻 Author

**Guniganti Kalyan**

Machine Learning | Data Science | AI Engineer

## ⭐ Conclusion

This project demonstrates how Machine Learning can be used to predict house prices based on historical housing data.

By implementing the Linear Regression algorithm, the project provides an approach to estimating property prices using multiple housing characteristics.

---

⭐ If you find this project useful, don't forget to give this repository a star!
