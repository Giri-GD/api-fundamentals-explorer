import streamlit as st
import pandas as pd

from weather import get_weather
from github_info import get_repos
from countries import get_country
from utils import measure_api_call


st.title("API Fundamentals Explorer")

st.write("Interactive dashboard demonstrating REST API integrations.")


# WEATHER

st.header("Weather API")

city = st.text_input("Enter City")

if st.button("Get Weather"):

    data, latency = measure_api_call(get_weather, city)

    if data:
        df = pd.DataFrame([data])
        st.table(df)
        st.success(f"API latency: {latency} ms")
    else:
        st.error("Weather data not found")


# GITHUB

st.header("GitHub Repository Explorer")

username = st.text_input("GitHub Username")

if st.button("Fetch Repositories"):

    repos, latency = measure_api_call(get_repos, username)

    if repos:
        df = pd.DataFrame(repos)
        st.dataframe(df)
        st.success(f"API latency: {latency} ms")
    else:
        st.error("Could not fetch repositories")


# COUNTRY

st.header("Country Information")

country = st.text_input("Country Name")

if st.button("Get Country Info"):

    data, latency = measure_api_call(get_country, country)

    if data:
        df = pd.DataFrame([data])
        st.table(df)
        st.success(f"API latency: {latency} ms")
    else:
        st.error("Country not found")
