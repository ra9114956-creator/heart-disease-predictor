import streamlit as st
import joblib
import numpy as np

st.title("Heart Disease Predictor")
model = joblib.load("model.pkl")

age = st.number_input("Age", 18, 100, 50)
bp = st.number_input("BP", 80, 220, 120)
chol = st.number_input("Chol", 100, 600, 200)
hr = st.number_input("Max HR", 60, 220, 150)

if st.button("Predict"):
    pred = model.predict(np.array([[age, bp, chol, hr]]))[0]
    st.write("Risk" if pred == 1 else "Low Risk")
