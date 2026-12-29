# Mangalore Weather App

## Project Description
I built a simple terminal-based Python application that connects to a public weather API, fetches real-time weather data for Mangalore (`12.9172, 74.8560`), processes the JSON response, and displays the current time (IST), temperature, wind speed, and wind direction in the terminal.

## API Name and Endpoint Used
- **API Name:** Open-Meteo Forecast API (no API key required)
- **Endpoint:** `https://api.open-meteo.com/v1/forecast?latitude=12.9172&longitude=74.8560&current_weather=true&timezone=Asia/Kolkata`

## API Integration File
- `weather.py`

## Instructions to Run the Application
1. Ensure Python 3 is installed on your system (no external packages are required).
2. Open a terminal in the project folder.
3. Run the script:
   ```bash
   python weather.py
