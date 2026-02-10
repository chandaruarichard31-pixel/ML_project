import streamlit as st
import joblib
import numpy as np

#----title
st.title("AI PREDICTION APP")
st.write("Enter the data below to get prediction")

#----To take the input
fish_type = st.number_input("Enter fish_type")
weather = st.number_input("Enter weather")
season = st.number_input("Enter season")
fishermen = st.number_input("Enter fishermen", min_value=1)

if st.button("Predict"):
    st.write("Processing prediction...")
    
    data_input = np.array([[fish_type, weather, season, fishermen]])

    
    try:
        #-----write type of model
        model=joblib.load("ml_project.pkl")
        
        data_input = np.zeros((1, 18)) 
        
        data_input[0, 0] = fish_type
        data_input[0, 1] = weather
        data_input[0, 2] = season
        data_input[0, 3] = fishermen
        
        prediction =model.predict(data_input)
        
        #----show result
        st.success("Result is: {prediction[0]} kg")
        
    except Exception as e:
        st.error("there is error: {e}")
