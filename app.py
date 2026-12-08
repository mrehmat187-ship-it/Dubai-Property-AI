import streamlit as st
import joblib
import pandas as pd


model = joblib.load('dubai_model.pkl')

st.title('Dubai Property Price Predictor')
st.caption('Built by Aysha | Rehmat AI')

sqft = st.number_input('Enter Area (Sqft)', min_value=300, max_value=10000, value=1500)
rooms = st.number_input('Enter Number of Rooms', min_value=1, max_value=10, value=3)

if st.button('Predict Price'):
    data = pd.DataFrame({'sqft': [sqft], 'rooms': [rooms]})
    price = model.predict(data)
    st.success(f'Estimated Price: {int(price[0])} AED')
