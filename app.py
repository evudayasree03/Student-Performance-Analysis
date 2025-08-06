import streamlit as st
import pandas as pd
import joblib

model = joblib.load('model.pkl')
st.header("🎓 Student Performance Analysis")

hours_studies = st.number_input("Enter the number of hours studied: ",value=0)
previous = st.number_input("Enter the previous scores: ", value=0)
extra = st.number_input("Whether participated in extra-curricular activities(If Yes: 1 , No: 0) : ",value=0)
sleep = st.number_input("Enter hours of sleep: ",value=0)
sample = st.number_input("Enter the no. of sample question papers solved: ", value=0)

if st.button("Predict"):
    input_data =[[hours_studies,previous,extra,sleep,sample]]
    res = model.predict(input_data)
    pred_score = res[0]
    st.success(f"Predicted Score: {pred_score: .2f}")
    if pred_score >= 60:
        st.info("🎉 Congratulations!! You are eligible for placements.")
    else:
        st.warning("❌ Sorry!! You are not eligible for placements.")