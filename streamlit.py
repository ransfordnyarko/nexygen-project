import streamlit as st
import requests

API_URL = "http://localhost:8000/forecast"

st.title("NexyGen Emission Forecasting")
st.markdown("Forecast Scope 1 and Scope 2 emissions using our pre-trained models.")

with st.form("forecast_form"):
    st.subheader("Emission Info")

    col1, col2 = st.columns(2)

    with col1:
        emission_type = st.selectbox("Select Emission Type", ["Scope 1", "Scope 2"])
        steps = st.number_input("Number of Steps to Forecast", min_value=1, max_value=365, value=30, help="Enter the number of future time steps to forecast (e.g., 30 for 30 days)")

    submitted = st.form_submit_button("Get Forecast")

if submitted: 
    payload = {
        "emission_type": emission_type,
        "steps": steps
    }

    try: 
        response = requests.post(API_URL, json=payload, timeout=10)
        response.raise_for_status()
        data = response.json()
        forecast = data["forecast"]
        dates = data["dates"]

        st.write(f"Predicted {emission_type} Emissions forecast:")
        for date, forecast_value in zip(dates, forecast):
            st.write(f"{date}: {forecast_value:.2f} metric tons CO2e")

    except requests.exceptions.ConnectionError as e:
        st.error(f"Could not connect to the backend. Make sure the API is running. Error: {e}   ")
    except requests.exceptions.HTTPError as e:
        st.error(f"HTTP error occurred: {e.response.text}")
    except Exception as e:
        st.error(f"An error occurred: {e}")