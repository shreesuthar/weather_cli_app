from weather import get_weather, get_forecast


def show_weather(data):

    city = data["name"]
    temp = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    description = data["weather"][0]["description"]

    print("\nWeather in", city)
    print("Temperature:", temp, "°C")
    print("Humidity:", humidity, "%")
    print("Condition:", description)


def show_forecast(data):

    print("\nNext Forecasts:\n")

    for item in data["list"][:5]:

        time = item["dt_txt"]
        temp = item["main"]["temp"]
        desc = item["weather"][0]["description"]

        print(time, "|", temp, "°C |", desc)


def main():

    city = input("Enter city name: ")

    weather_data = get_weather(city)

    if weather_data:
        show_weather(weather_data)

    forecast_data = get_forecast(city)

    if forecast_data:
        show_forecast(forecast_data)


if __name__ == "__main__":
    main()
