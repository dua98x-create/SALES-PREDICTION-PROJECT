# Sales Prediction Using Linear Regression

## Project Overview
This project uses a Linear Regression model to predict product sales based on advertising budgets spent on TV, Radio, and Newspaper advertisements.

The model is trained using a dataset and allows users to enter advertising budgets through a Streamlit web application to get predicted sales.

## Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit

## Machine Learning Model
**Linear Regression**

The model is trained using the following input features:
- TV Advertising Budget
- Radio Advertising Budget
- Newspaper Advertising Budget

**Target Variable:** Sales

## Project Workflow
1. Load the dataset using Pandas.
2. Separate input features and target variable.
3. Split the dataset into training and testing sets.
4. Train the Linear Regression model.
5. Evaluate the model using Mean Absolute Error and R² Score.
6. Build a Streamlit application for sales prediction.
7. Enter advertising budgets to get predicted sales.

## Project Structure
```text
Sales-Prediction/
│
├── app.py
├── linearreg.csv
└── README.md
```

## Installation

Clone the repository:

```bash
git clone YOUR_REPOSITORY_LINK
```

Install the required libraries:

```bash
pip install pandas numpy scikit-learn streamlit
```

## Run the Application

```bash
streamlit run app.py
```

## Application Features
- Accepts TV advertising budget.
- Accepts Radio advertising budget.
- Accepts Newspaper advertising budget.
- Predicts sales using the trained Linear Regression model.

## Evaluation Metrics
- Mean Absolute Error (MAE)
- R² Score

## Conclusion
This project demonstrates how Linear Regression can be used for sales prediction and how a machine learning model can be integrated into a Streamlit application for interactive predictions.
