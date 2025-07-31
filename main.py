import streamlit as st
import plotly.express as px
import requests
from datetime import datetime

st.title("Weather Forecast for the Next Days")


place = st.text_input("Place: ")
days = st.slider("Forecast Days", min_value=1, max_value=5,
                 help="Select the number of forecasted days")
option = st.selectbox("Select data to view",
                      ("Temperature", "Sky"))
st.subheader(f"{option} for the next {days} days in {place}")

def get_data(day):
    dates = ["2025-25-10","2025-26-10","2025-27-10"]

    temperature = [10, 11, 14]
    temperature = [day * i for i in temperature]
    return dates, temperature

dates, temperatures = get_data(days)
figure = px.line(x=dates, y=temperatures, labels={"x": "Date", "y": "Temperature (C)"})
st.plotly_chart(figure)
