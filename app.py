import streamlit as st
import pandas as pd
import numpy as np
import pickle

model = pickle.load(open('model.pkl', 'rb'))

st.title("Hospital Patient Health Risk Predictor")

age = st.number_input('Age', 18, 100)
sex = st.selectbox('Sex', [0, 1])
cp = st.selectbox('Chest Pain Type (cp)', [0, 1, 2, 3])
trestbps = st.number_input('Resting Blood Pressure', 80, 200)
chol = st.number_input('Serum Cholesterol (mg/dl)', 100, 400)
fbs = st.selectbox('Fasting Blood Sugar > 120 mg/dl', [0, 1])
restecg = st.selectbox('Resting ECG results', [0, 1, 2])
thalach = st.number_input('Maximum Heart Rate Achieved', 60, 200)
exang = st.selectbox('Exercise Induced Angina', [0, 1])
oldpeak = st.number_input('Oldpeak (ST depression)', 0.0, 6.0, step=0.1)
slope = st.selectbox('Slope of Peak Exercise ST Segment', [0, 1, 2])
ca = st.selectbox('Number of major vessels colored by fluoroscopy (ca)', [0, 1, 2, 3, 4])
thal = st.selectbox('Thalassemia', [0, 1, 2, 3])

if st.button('Predict Risk'):
    input_data = np.array([[age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal]])
    prediction = model.predict(input_data)
    
    if prediction[0] == 1:
        st.error('High Risk of Heart Disease')
    else:
        st.success('Low Risk of Heart Disease')