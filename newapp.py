import streamlit as st
import requests

st.title(" 🎓👩‍🎓Students Pass/Fail Prediction")
st.write("Enter the details of the student to predict if they will pass or fail.")
#input fields 
mark1=st.number_input("Maths  Marks", min_value=0, max_value=100, step=1)
mark2=st.number_input("Science Marks", min_value=0, max_value=100, step=1)
mark3=st.number_input("english   Marks", min_value=0, max_value=100, step=1)
features=[mark1,mark2,mark3]
# button to predict


if st.button("Predict"):
    # API call to the prediction endpoint
    response = requests.post("http://localhost:8000/predict", json={"features": features})
    
    if response.status_code == 200:
        prediction = response.json().get("prediction")
        if prediction == 1:
            st.success("The student is predicted to pass.")
        else:
            st.error("The student is predicted to fail.")
    else:
        st.error("Error in prediction. Please try again later.")