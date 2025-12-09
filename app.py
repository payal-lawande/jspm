import streamlit as st
import pickle
import numpy as np

# Load the model
with open('lrmodel_sustainable.pkl', 'rb') as f:
    model = pickle.load(f)

# Title for your application
st.title("Sustainability Checker!!")

# Inputs
carbon_emissions = st.number_input("Carbon emissions amount:", min_value=0.0, format="%f")
energy_output = st.number_input("Enter the energy output generated:", min_value=0.0, format="%f")
renewability_index = st.number_input("Enter the renewability index:", min_value=0.0, format="%f")
cost_efficiency = st.number_input("Enter the cost efficiency:", min_value=0.0, format="%f")

# Predict
if st.button("Predict"):
    # Prepare input
    input_data = np.array([[carbon_emissions, energy_output, renewability_index, cost_efficiency]])

    prediction = model.predict(input_data)

    # Display the result
    if prediction[0] == 1:
        st.success("Congrats! It is sustainable.")
    else:
        st.info("It is not sustainable. Needs improvement.")
