import streamlit as st
import joblib
import numpy as np

#-----Add Background Color using CSS
page_bg_img = """
<style>
[data-testid="stAppViewContainer"] {
    background-color:casper; 
}
</style>
"""
st.markdown(page_bg_img, unsafe_allow_html=True)

#------show model
model = joblib.load("ml_project.pkl")

# ----- -Title
st.title("PREDICTION _TANZANIA FISH")
st.write("Fill the input below to get your prediction")

#-------The input shown below 
fish_type = st.selectbox("fish_type:", ["Anchovy", "Catfish", "Dagaa", "Kuhe", "Mackerel", "Perch", "Sangara", "Sardine", "Snapper", "Tilapia", "Tuna"])
weather = st.selectbox("weather:", ["Cloudy", "Dry", "Rainy", "Sunny"])
season = st.selectbox("season:", ["Dry", "Rainy"])
fishermen = st.number_input("fishermen:", min_value=1)

if st.button("Predict"):
    try:
#....... Proper indentation (8 spaces)
        data_input = np.zeros((1, 18))
        
#........ Logic to process inputs would go here
        prediction = model.predict(data_input)
        st.success(f"The predicted value is: {prediction[0]:.2f}kg")
        
    except Exception as e:
        st.error(f"An error occurred: {e}")


