import requests
from datetime import datetime
from common.tools import kelvin_to_celsius


def get_weather(city):

    API_KEY = "0b3ec0d8913083cd854d3c0719975d51" # Nie powinien być na widoku!

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}"

    try:
        response = requests.get(url)
        data = response.json()

        record = {
            "city":data.get("name"),
            "temp": kelvin_to_celsius(data.get("main").get("temp")),
            "feels_like": kelvin_to_celsius(data.get("main").get("feels_like")),
            "wind": data.get("wind").get("speed"),
            "humidity": data.get("main").get("humidity"),
            "pressure": data.get("main").get("pressure"),
            "description": data.get("weather")[0].get("description"),
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }


        return record
    except Exception as e:
        print(e)

