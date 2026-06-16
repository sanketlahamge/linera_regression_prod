import os                       #to check if the model directory exists
import joblib                   #to read the model
import streamlit as st          #to create the web app
import pandas as pd             #to create a dataframe for the input data and to read the csv file in train.py


st.title("sales predisction")
st.set_page_config(page_title="sales predisction", page_icon=":chart_with_upwards_trend:",layout="wide")

st.title("Sales Prediction App")
st.write("Enter the details of TV, Radio, and Newspaper advertising budgets to predict sales.")

model = joblib.load("models/linear_regression_model.pkl")

tv_budget = st.number_input("TV Advertising Budget", min_value=0.0, step=0.01)
radio_budget = st.number_input("Radio Advertising Budget", min_value=0.0, step=0.01)
newspaper_budget = st.number_input("Newspaper Advertising Budget", min_value=0.0, step=0.01)
if st.button("Predict Sales"):
    input_data = pd.DataFrame({
        'TV': [tv_budget],
        'Radio': [radio_budget],
        'Newspaper': [newspaper_budget]
    })
    
    prediction = model.predict(input_data)[0]
    st.success(f"Predicted Sales: {prediction:.2f} units")