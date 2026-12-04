import joblib
import pandas as pd
import streamlit as st

# Load the saved model
model = joblib.load('car_price_model.pkl')

# App title and description
st.set_page_config(page_title='Used Car Price Predictor', page_icon='🚗')
st.title('🚗 Used Car Price Prediction App')
st.write(
    'Enter the details of the car below to estimate its selling price in Lakhs.'
)

# User Inputs
car_age = st.number_input('Car Age (in years)', min_value=0, max_value=30, value=3)
km_driven = st.number_input(
    'Kilometres Driven', min_value=0, max_value=500000, value=30000, step=1000
)
mileage = st.number_input(
    'Mileage (km/l)', min_value=5.0, max_value=40.0, value=20.0, step=0.5
)

# Predict button
if st.button('Predict Price'):
  # Format input data to match the training DataFrame columns
  input_data = pd.DataFrame({
      'Car_Age': [car_age],
      'Kilometers_Driven': [km_driven],
      'Mileage': [mileage],
  })

  # Make prediction
  prediction = model.predict(input_data)[0]

  # Ensure price doesn't display as negative for extreme inputs
  predicted_price = max(0.0, prediction)

  # Display result
  st.success(f'Estimated Selling Price: **₹ {predicted_price:.2f} Lakhs**')
Use code with caution.

2. Create requirements.txt

Create another file in the same folder named requirements.txt and add these exact library names so Streamlit kno
