import requests
import sys
import csv


def get_coordinates(city):

    url = "https://geocoding-api.open-meteo.com/v1/search"

    params = {
        "name": city,
        "count": 1,
        "language": "en",
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()

    except requests.exceptions.RequestException:
        print("Failed to retrieve data.")
        sys.exit()

    data = response.json()

    if "results" not in data:
        print("City not found.")
        sys.exit()

    latitude = data["results"][0]["latitude"]
    longitude = data["results"][0]["longitude"]

    return latitude, longitude


def get_weather(latitude, longitude):

    weather_url = "https://api.open-meteo.com/v1/forecast"

    weather_params = {
        "latitude": latitude,
        "longitude": longitude,
        "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum",
        "timezone": "auto",
    }

    try:
        weather_response = requests.get(
            weather_url,
            params=weather_params,
            timeout=10,
        )
        weather_response.raise_for_status()

    except requests.exceptions.RequestException:
        print("Failed to retrieve weather data.")
        sys.exit()

    weather_data = weather_response.json()

    return weather_data


def make_weather_list(weather_data):

    weather_lis = []

    for i in range(len(weather_data["daily"]["time"])):

        date = weather_data["daily"]["time"][i]
        max_temperature = weather_data["daily"]["temperature_2m_max"][i]
        min_temperature = weather_data["daily"]["temperature_2m_min"][i]
        precipitation = weather_data["daily"]["precipitation_sum"][i]

        weather_dic = {
            "date": date,
            "max_temperature": max_temperature,
            "min_temperature": min_temperature,
            "precipitation": precipitation,
        }

        weather_lis.append(weather_dic)

    return weather_lis


def save_weather(weather_lis):

    with open("weather.csv", "w", encoding="utf-8", newline="") as file:

        writer = csv.writer(file)

        writer.writerow(
            [
                "Date",
                "Max_Temperature",
                "Min_Temperature",
                "Precipitation",
            ]
        )

        for weather in weather_lis:
            writer.writerow(
                [
                    weather["date"],
                    weather["max_temperature"],
                    weather["min_temperature"],
                    weather["precipitation"],
                ]
            )


def analyze_weather(weather_lis):

    max_temperature_lis = []

    for i in range(len(weather_lis)):

        max_temperature_factor = weather_lis[i]["max_temperature"]
        max_temperature_lis.append(max_temperature_factor)

    max_temperature_average = sum(max_temperature_lis) / len(weather_lis)

    highest_temperature = max(max_temperature_lis)

    for weather in weather_lis:

        if weather["max_temperature"] == highest_temperature:
            highest_temperature_date = weather["date"]

    rainydays = 0

    for weather in weather_lis:

        if weather["precipitation"] >= 1:
            rainydays = rainydays + 1

    return (
        max_temperature_average,
        highest_temperature_date,
        highest_temperature,
        rainydays,
    )


def save_summary(
    max_temperature_average,
    highest_temperature_date,
    highest_temperature,
    rainydays,
):

    with open(
        "weather_summary.csv",
        "w",
        encoding="utf-8",
        newline="",
    ) as file:

        writer = csv.writer(file)

        writer.writerow(
            [
                "Average_Max_Temperature",
                "Highest_Temperature_Date",
                "Highest_Temperature",
                "Rainy_Days",
            ]
        )

        writer.writerow(
            [
                round(max_temperature_average, 1),
                highest_temperature_date,
                highest_temperature,
                rainydays,
            ]
        )
    

city = input("Enter a city name: ")

latitude, longitude = get_coordinates(city)

weather_data = get_weather(latitude, longitude)

weather_lis = make_weather_list(weather_data)

save_weather(weather_lis)

(
    max_temperature_average,
    highest_temperature_date,
    highest_temperature,
    rainydays,
) = analyze_weather(weather_lis)

save_summary(
    max_temperature_average,
    highest_temperature_date,
    highest_temperature,
    rainydays,
)

print(
    f"Average maximum temperature: {max_temperature_average:.1f}°C\n"
    f"Highest maximum temperature: {highest_temperature}°C\n"
    f"Date of highest maximum temperature: {highest_temperature_date}\n"
    f"Days with precipitation of 1 mm or more: {rainydays}"
)
