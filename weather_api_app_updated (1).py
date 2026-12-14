"""
Dhaka Weather Console App
Uses the OpenWeather API to display current weather and forecast data.

Setup:
    pip install requests

Set your API key before running:
    Windows PowerShell:
        $env:OPENWEATHER_API_KEY="YOUR_NEW_API_KEY"

    macOS / Linux:
        export OPENWEATHER_API_KEY="YOUR_NEW_API_KEY"

If the environment variable is not set, the program asks for the API key.
"""

import csv
import os
import requests
from datetime import datetime, timezone, timedelta


# ---------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------
BASE_URL = "https://api.openweathermap.org/data/2.5"
CITY = "Dhaka"
LOCATION = {
    "lat": 23.8103,
    "lon": 90.4125
}
UNITS = "metric"  # Temperature: Celsius, wind speed: m/s
CSV_FILE = "dhaka_forecast.csv"
REQUEST_TIMEOUT = 10


# ---------------------------------------------------------------
# Setup helpers
# ---------------------------------------------------------------
def get_api_key():
    """Read the API key from an environment variable or ask the user."""
    api_key = os.environ.get("OPENWEATHER_API_KEY", "").strip()

    while not api_key:
        api_key = input("Enter your OpenWeather API key: ").strip()
        if not api_key:
            print("API key cannot be empty. Please try again.")

    return api_key


def local_time(timestamp, offset_seconds, fmt="%Y-%m-%d %H:%M"):
    """Convert a UNIX timestamp to the city's local time."""
    city_timezone = timezone(timedelta(seconds=offset_seconds))
    return datetime.fromtimestamp(
        timestamp,
        tz=city_timezone
    ).strftime(fmt)


# ---------------------------------------------------------------
# API request helper
# ---------------------------------------------------------------
def fetch_json(endpoint, api_key):
    """
    Send a request to an OpenWeather endpoint.

    Returns:
        (True, response_data) when the request succeeds.
        (False, error_message) when the API returns an error status.
    """
    url = f"{BASE_URL}/{endpoint}"

    params = {
        "lat": LOCATION["lat"],
        "lon": LOCATION["lon"],
        "appid": api_key,
        "units": UNITS
    }

    response = requests.get(
        url,
        params=params,
        timeout=REQUEST_TIMEOUT
    )

    if response.status_code == 200:
        return True, response.json()

    if response.status_code == 401:
        return False, (
            "Error 401: API key rejected. Check your key or wait "
            "for a new key to activate."
        )

    if response.status_code == 404:
        return False, "Error 404: requested weather data was not found."

    if response.status_code == 429:
        return False, "Error 429: too many requests. Please wait and try again."

    return False, f"Error {response.status_code}: request failed."


def get_forecast(api_key):
    """
    Get forecast slots and add a local-time value to each slot.

    The forecast API provides data in 3-hour intervals.
    """
    ok, data = fetch_json("forecast", api_key)

    if not ok:
        return False, data

    offset = data["city"]["timezone"]
    forecast_slots = data["list"]

    for slot in forecast_slots:
        slot["local"] = local_time(slot["dt"], offset)

    return True, forecast_slots


# ---------------------------------------------------------------
# Feature 1: Current weather
# ---------------------------------------------------------------
def show_current(api_key):
    ok, data = fetch_json("weather", api_key)

    if not ok:
        print(data)
        return

    offset = data["timezone"]
    sunrise = local_time(data["sys"]["sunrise"], offset, "%I:%M %p")
    sunset = local_time(data["sys"]["sunset"], offset, "%I:%M %p")

    print(f"\n=== Current Weather in {data['name']} ===")
    print(f"Condition  : {data['weather'][0]['description'].title()}")
    print(
        f"Temperature: {data['main']['temp']:.1f}°C "
        f"(Feels like {data['main']['feels_like']:.1f}°C)"
    )
    print(f"Humidity   : {data['main']['humidity']}%")
    print(f"Wind       : {data['wind']['speed']} m/s")
    print(f"Sunrise    : {sunrise}")
    print(f"Sunset     : {sunset}")


# ---------------------------------------------------------------
# Feature 2: Next 24 hours
# ---------------------------------------------------------------
def show_next_24h(api_key):
    ok, slots = get_forecast(api_key)

    if not ok:
        print(slots)
        return

    print("\n=== Next 24 Hours (Every 3 Hours) ===")

    for slot in slots[:8]:
        temperature = slot["main"]["temp"]
        description = slot["weather"][0]["description"]
        rain_chance = slot["pop"] * 100

        print(
            f"{slot['local']} | {temperature:5.1f}°C | "
            f"{description:<20} | Rain chance: {rain_chance:3.0f}%"
        )


# ---------------------------------------------------------------
# Feature 3: Five-day daily summary
# ---------------------------------------------------------------
def show_daily_summary(api_key):
    """Group forecast slots by date and calculate daily weather summaries."""
    ok, slots = get_forecast(api_key)

    if not ok:
        print(slots)
        return

    days = {}

    for slot in slots:
        day = slot["local"][:10]

        if day not in days:
            days[day] = []

        days[day].append(slot)

    print("\n=== Five-Day Weather Summary ===")
    print(
        f"{'Date':<12}{'Min':>9}{'Max':>9}"
        f"{'Average':>10}{'Max Rain':>13}"
    )
    print("-" * 53)

    for day in sorted(days):
        temperatures = [
            slot["main"]["temp"] for slot in days[day]
        ]
        rain_chance = max(
            slot["pop"] for slot in days[day]
        ) * 100

        minimum = min(temperatures)
        maximum = max(temperatures)
        average = sum(temperatures) / len(temperatures)

        print(
            f"{day:<12}{minimum:>8.1f}C{maximum:>8.1f}C"
            f"{average:>9.1f}C{rain_chance:>11.0f}%"
        )


# ---------------------------------------------------------------
# Feature 4: Save forecast to CSV
# ---------------------------------------------------------------
def save_forecast_csv(api_key):
    ok, slots = get_forecast(api_key)

    if not ok:
        print(slots)
        return

    fields = [
        "local_time",
        "temp",
        "feels_like",
        "humidity",
        "description",
        "rain_chance"
    ]

    with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()

        for slot in slots:
            writer.writerow({
                "local_time": slot["local"],
                "temp": slot["main"]["temp"],
                "feels_like": slot["main"]["feels_like"],
                "humidity": slot["main"]["humidity"],
                "description": slot["weather"][0]["description"],
                "rain_chance": round(slot["pop"] * 100)
            })

    print(f"Successfully saved {len(slots)} forecast rows to {CSV_FILE}.")


# ---------------------------------------------------------------
# Menu
# ---------------------------------------------------------------
def show_menu():
    print("\n" + "=" * 35)
    print("          DHAKA WEATHER APP")
    print("=" * 35)
    print("1. Current weather")
    print("2. Next 24 hours forecast")
    print("3. Five-day daily summary")
    print("4. Save forecast to CSV")
    print("5. Exit")
    print("=" * 35)


def main():
    print("Welcome to the Dhaka Weather App!")

    api_key = get_api_key()

    while True:
        show_menu()
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            show_current(api_key)

        elif choice == "2":
            show_next_24h(api_key)

        elif choice == "3":
            show_daily_summary(api_key)

        elif choice == "4":
            save_forecast_csv(api_key)

        elif choice == "5":
            print("Thank you for using the Dhaka Weather App. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
