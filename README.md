# Weather Forecast API & Data Analysis Tool

[日本語版はこちら](README_ja.md)

A Python tool that retrieves weather forecast data from the Open-Meteo API based on a user-entered city name, analyzes temperature and precipitation data, and exports the results to CSV files.

This project demonstrates API integration, JSON data processing, data analysis, CSV automation, error handling, and function-based Python program design.

## Overview

The program accepts a city name from the user and uses the Open-Meteo Geocoding API to obtain its latitude and longitude.

It then retrieves weather forecast data from the Open-Meteo Weather Forecast API and processes daily temperature and precipitation information.

The program also generates summary statistics and saves both the raw forecast data and analysis results to CSV files.

## Features

- Converts a city name into latitude and longitude
- Retrieves weather forecast data using the Open-Meteo API
- Retrieves daily maximum temperature
- Retrieves daily minimum temperature
- Retrieves daily precipitation
- Automatically uses the appropriate timezone for the selected city
- Calculates the average maximum temperature
- Identifies the highest maximum temperature and its date
- Counts days with precipitation of 1 mm or more
- Saves daily weather data to `weather.csv`
- Saves analysis results to `weather_summary.csv`
- Handles HTTP request errors
- Handles cases where a city cannot be found

## Technologies

- Python
- Requests
- Open-Meteo Geocoding API
- Open-Meteo Weather Forecast API
- JSON
- CSV
- Git
- GitHub
- Black

## Requirements

- Python 3
- requests

Install the required library:

    python -m pip install requests

## Usage

Run the program:

    python weather-forecast.py

Enter a city name:

    都市名を入力してください: Tokyo

Example output:

    平均最高気温：28.3℃
    最大最高気温：31.5℃
    最大最高気温の日付：2026-09-04
    降水量1mm以上の日数：3日

## Processing Flow

1. Receive a city name from the user
2. Send a request to the Open-Meteo Geocoding API
3. Retrieve the city's latitude and longitude
4. Send the coordinates to the Open-Meteo Weather Forecast API
5. Retrieve daily temperature and precipitation data
6. Convert the API response into Python data structures
7. Calculate summary statistics
8. Save daily weather data to CSV
9. Save analysis results to a separate CSV file
10. Display summary results in the terminal

## Output Files

### `weather.csv`

Contains the daily weather forecast data.

Example:

    日付,最高気温,最低気温,降水量
    2026-09-01,30.1,24.2,0.0
    2026-09-02,29.5,23.8,2.1

### `weather_summary.csv`

Contains the calculated summary statistics.

Example:

    平均最高気温,最大最高気温日,最大最高気温,雨天日数
    28.3,2026-09-04,31.5,3

## Error Handling

The program handles several possible errors.

### API or Network Error

If the program cannot retrieve data from the API, it displays an error message and exits.

### City Not Found

If the entered city cannot be found by the geocoding API, the program displays:

    都市が見つかりません

This prevents the program from attempting to retrieve weather data using invalid coordinates.

## Project Structure

    weather-forecast/
    ├── weather-forecast.py
    ├── weather.csv
    ├── weather_summary.csv
    ├── README.md
    └── README_ja.md

## What I Learned

Through this project, I practiced:

- Working with REST APIs using `requests`
- Sending query parameters with HTTP requests
- Processing JSON responses
- Accessing nested dictionaries and lists
- Converting API data into structured Python objects
- Working with latitude and longitude data
- Handling city-based timezone settings
- Processing weather forecast data
- Calculating averages and minimum/maximum values
- Filtering and counting data based on conditions
- Exporting data to CSV files
- Separating processing logic into reusable functions
- Handling HTTP and input-related errors
- Formatting Python code with Black
- Managing and publishing a project with Git and GitHub

## Purpose

The goal of this project was to build a complete Python workflow for:

**User input → API request → JSON processing → data analysis → CSV export**

rather than simply retrieving data from an API.

It serves as a practical demonstration of Python API integration and data automation.
