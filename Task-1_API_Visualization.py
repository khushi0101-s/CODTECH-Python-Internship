import requests
import matplotlib.pyplot as plt

# -----------------------------
# CONFIGURATION
# -----------------------------
API_KEY = "YOUR_API_KEY"   # Replace with your OpenWeatherMap API key
CITY = "Delhi"

# -----------------------------
# FETCH WEATHER DATA
# -----------------------------
url = f"http://api.openweathermap.org/data/2.5/forecast?q={CITY}&appid={API_KEY}&units=metric"
response = requests.get(url)
data = response.json()

# -----------------------------
# PROCESS DATA
# -----------------------------
dates = []
temperatures = []

for item in data["list"][:10]:
    dates.append(item["dt_txt"])
    temperatures.append(item["main"]["temp"])

# -----------------------------
# VISUALIZATION
# -----------------------------
plt.figure(figsize=(10, 5))
plt.plot(dates, temperatures, marker='o')
plt.xticks(rotation=45)
plt.xlabel("Date & Time")
plt.ylabel("Temperature (°C)")
plt.title(f"Temperature Forecast for {CITY}")
plt.tight_layout()
plt.show()
