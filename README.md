# 🌦️ Dhaka Weather API

A Python-based Weather Console Application powered by the **OpenWeather API**. This project fetches real-time weather information, displays upcoming forecasts, summarizes daily weather conditions, and exports forecast data into CSV format.

## 🚀 Features

- 🌡️ Current Weather Information
- 🕒 Next 24 Hours Weather Forecast
- 📅 5-Day Daily Weather Summary
- 🌧️ Rain Probability
- 🌅 Sunrise and Sunset Times
- 💾 Export Weather Data to CSV
- 🔑 Secure API Key Configuration
- 📍 Dhaka Location-Based Weather Data

## 🛠️ Technologies Used

- Python
- OpenWeather API
- Requests
- CSV
- Datetime
- JSON

## 📦 Installation

**1. Clone the repository**

```bash
git clone https://github.com/YOUR_USERNAME/dhaka-weather-api.git
```

**2. Navigate to the project folder**

```bash
cd dhaka-weather-api
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Configure your API Key**

Get your API key from [OpenWeather](https://openweathermap.org/api).

Windows PowerShell:

```powershell
$env:OPENWEATHER_API_KEY="YOUR_API_KEY"
```

Linux / macOS:

```bash
export OPENWEATHER_API_KEY="YOUR_API_KEY"
```

**5. Run the application**

```bash
python weather_api_app.py
```

## 📋 Application Menu

```text
===== DHAKA WEATHER APP =====

1. Current weather
2. Next 24 hours forecast
3. Five-day daily summary
4. Save forecast to CSV
5. Exit
```

## 📁 Project Structure

```text
dhaka-weather-api/
│
├── weather_api_app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 📊 CSV Export

The application saves forecast information in `dhaka_forecast.csv`, including:

- Local Time
- Temperature
- Feels Like Temperature
- Humidity
- Weather Description
- Rain Probability

## 🔐 Security

The API key is read from an environment variable instead of being stored directly in the source code.

Never upload your private API key to GitHub.

## 🎯 Project Goal

The goal of this project is to practice Python API integration, JSON data handling, functions, dictionaries, lists, loops, date and time conversion, and CSV file handling.

## 👨‍💻 Author

**Munayam Rahman**

CST Student | Python Programmer | Aspiring ML Engineer

---

⭐ If you find this project useful, consider giving it a star!
