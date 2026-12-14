import requests
from langchain.tools import tool


@tool
def get_weather(city: str) -> str:
    """
    Fetch current weather information for a given city.
    Use this tool whenever current weather information is needed.
    """

    # Step 1: Find city coordinates
    geo_url = "https://geocoding-api.open-meteo.com/v1/search"

    geo_response = requests.get(
        geo_url,
        params={
            "name": city,
            "count": 1,
            "format": "json"
        },
        timeout=15
    )

    geo_response.raise_for_status()
    geo_data = geo_response.json()

    if not geo_data.get("results"):
        return f"Could not find the city: {city}"

    location = geo_data["results"][0]

    latitude = location["latitude"]
    longitude = location["longitude"]

    # Step 2: Fetch weather using coordinates
    weather_url = "https://api.open-meteo.com/v1/forecast"

    weather_response = requests.get(
        weather_url,
        params={
            "latitude": latitude,
            "longitude": longitude,
            "current": (
                "temperature_2m,"
                "precipitation,"
                "precipitation_probability,"
                "weather_code,"
                "wind_speed_10m"
            )
        },
        timeout=15
    )

    weather_response.raise_for_status()

    weather = weather_response.json()["current"]

    # Step 3: Return weather information
    return (
        f"City: {city}\n"
        f"Temperature: {weather['temperature_2m']} °C\n"
        f"Precipitation: {weather['precipitation']} mm\n"
        f"Rain probability: "
        f"{weather.get('precipitation_probability', 'Unknown')}%\n"
        f"Wind speed: {weather['wind_speed_10m']} km/h\n"
        f"Weather code: {weather['weather_code']}"
    )