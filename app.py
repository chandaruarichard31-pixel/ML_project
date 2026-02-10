import streamlit as st
import joblib
import numpy as np

def set_bg_color():
    st.markdown(
        f"""
        <style>
        .stApp {{
            background-color:#e8f5e9;
            
        }}

        
        </style>
        """,
        unsafe_allow_html=True
    )

set_bg_color()


#------show model
model = joblib.load("ml_project.pkl")

# ---- -Title
st.title("PREDICTION _TANZANIA FISH")
st.write("Fill the input below to get your prediction:")

#-------The input shown below 
fish_type = st.selectbox("fish_type:", ["Anchovy", "Catfish", "Dagaa", "Kuhe", "Mackerel", "Perch", "Sangara", "Sardine", "Snapper", "Tilapia", "Tuna"])
weather = st.selectbox("weather:", ["Cloudy", "Dry", "Rainy", "Sunny"])
season = st.selectbox("season:", ["Dry", "Rainy"])
fishermen = st.number_input("fishermen:", min_value=1)

if st.button("Predict"):
    try:
        #-----create number of feature after encode
        data_input = np.zeros((1, 18))
        
        #-----Enter number fishermen
        data_input[0, 0] = fishermen
        
        #-----Prove the index of each column feature based on one_hot encoding
        fish_map = {"Anchovy":1, "Catfish":2, "Dagaa":3, "Kuhe":4, "Mackerel":5, "Perch":6, "Sangara":7, "Sardine":8, "Snapper":9, "Tilapia":10, "Tuna":11}
        weather_map = {"Cloudy":12, "Dry":13, "Rainy":14, "Sunny":15}
        season_map = {"Dry":16, "Rainy":17}

        #------It should show one for each choosen of user..(1).yes and (0).No
        if fish_type in fish_map:
            data_input[0, fish_map[fish_type]] = 1
        if weather in weather_map:
            data_input[0, weather_map[weather]] = 1
        if season in season_map:
            data_input[0, season_map[season]] = 1

        #------prediction
        prediction = model.predict(data_input)
        
        #------show the result
        st.success(f"result is : {prediction[0]:.2f} kg")
        
    except Exception as e:
        st.error("Error occur: {e}")


