import requests

API_KEY = "0bcb06ce701410860bfef0f14392d6b2"

def get_weather(city):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    try:
        response = requests.get(url)
        data = response.json()

        if response.status_code == 200:
            temp = data['main']['temp']
            humidity = data['main']['humidity']
            condition = data['weather'][0]['description']

            print("\n🌤 Weather Report")
            print(f"City: {city}")
            print(f"Temperature: {temp} °C")
            print(f"Humidity: {humidity}%")
            print(f"Condition: {condition}")

        else:
            print("\n❌ City not found. Please enter a valid city name.")

    except Exception as e:
        print("Error fetching weather data:", e)


city_name = input("Enter city name: ")
get_weather(city_name)
