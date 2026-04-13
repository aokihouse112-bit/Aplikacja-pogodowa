import requests

def get_weather(city, verify=False):

    API_KEY = "62ec6fd0c557cf6aa0419d7ebb300d42" # Nie powinien być na widoku!

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}"
    response = requests.get(url, verify=False)

    try:
        response = requests.get(url)
        data = response.json()

        record = {
            "city": data.get("name"),
            "temp": data.get("main").get("temp"),
            "feels_like": data.get("main").get("feels_like"),
            "wind": data.get("wind").get("speed"),
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "humidity": data.get("main").get("humidity"),
            "pressure": data.get("main").get("pressure"),
            "description": data.get("main")[0].get("pressure")
            # wilgotnosc
            # opis pogody
        #     ciśnienie
        }


        return record
    except Exception as e:
        print(e)


print(get_weather("Warszawa"))