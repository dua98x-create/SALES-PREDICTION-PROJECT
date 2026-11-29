#importing libraries
from sklearn import datasets
from sklearn.metrics import mean_absolute_error,r2_score
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
import pandas as pd
import numpy as np
import streamlit as st



df = pd.read_csv("linearreg.csv")
print(df)


x=df.drop(["Sales"],axis=1)
y=df["Sales"]
print(y)

# #test train split data
x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=42 )

#linear reg
lr=LinearRegression()
lr.fit(x_train,y_train)
y_pred=lr.predict(x_test)


#checking scores and error
mean_absolute_error(y_test,y_pred)
r2_score(y_test,y_pred)

#predicting system 
print(df.iloc[0])

TV_budget=230.1
Newspaper_budget=69.2
Radio_budget=37.8

def predict_sales(TV_budget,Newspaper_budget,Radio_budget):
    features=np.array([[TV_budget,Newspaper_budget,Radio_budget]])
    results=lr.predict(features)
    return results [0]
sales=predict_sales(TV_budget,Newspaper_budget,Radio_budget)
