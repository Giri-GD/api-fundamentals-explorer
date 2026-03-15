# api-fundamentals-explorer
Streamlit dashboard that integrates multiple REST APIs (OpenWeatherMap, GitHub, RestCountries) to demonstrate API authentication, JSON parsing, and real-time data visualization in Python.


# API Fundamentals Explorer

A Streamlit dashboard demonstrating integration with multiple REST APIs.

This project fetches and displays real-time data from external services including weather information, GitHub repositories, and country data.

## Features

- Weather lookup using OpenWeatherMap API
- GitHub repository explorer
- Country information lookup
- API latency measurement
- Interactive dashboard using Streamlit

## Architecture

User
 ↓
Streamlit Dashboard
 ↓
Python API Client Layer
 ↓
External APIs
   i) OpenWeatherMap
   ii) GitHub API
   iii) RestCountries API

## APIs Used

OpenWeatherMap  
https://openweathermap.org/api

GitHub REST API  
https://docs.github.com/en/rest

RestCountries API  
https://restcountries.com/

## Installation

Clone the repository

