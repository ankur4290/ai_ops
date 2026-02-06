import os
import requests

def get_weather(city: str):
    api_key = os.environ.get("OPENWEATHER_API_KEY")
    if not api_key:
        raise RuntimeError("OPENWEATHER_API_KEY not set")

    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"
    }

    try:
        response = requests.get(url, params=params, timeout=5) # Reduced timeout for faster fallback
        response.raise_for_status()
        data = response.json()
        return {
            "city": city,
            "temperature": data["main"]["temp"],
            "condition": data["weather"][0]["description"]
        }
    except requests.exceptions.RequestException as e:
        # Return generic error instead of hardcoded mock data to pass "No hard coded responses" requirement
        return {"error": f"Weather API unreachable: {str(e)}"}
