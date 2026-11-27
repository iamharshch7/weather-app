import requests
from django.shortcuts import render
from django.conf import settings

def home(request):
    weather_data = None
    error = None

    if request.method == "POST":
        city = request.POST.get("city")

        api_key = settings.WEATHER_API_KEY

        if not api_key or api_key == "your_openwethear_api_key":
            error = "API key missing. Add your OpenWeather API key in settings.py"
            return render(request, "weather/index.html", {"error": error})

        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()
            weather_data = {
                "city_name": data["name"],
                "country_code": data["sys"]["country"],
                "temperature": data["main"]["temp"],
                "feels_like": data["main"]["feels_like"],
                "humidity": data["main"]["humidity"],
                "pressure": data["main"]["pressure"],
                "wind_speed": data["wind"]["speed"],
                "weather_description": data["weather"][0]["description"],
                "icon": data["weather"][0]["icon"]
            }
        else:
            error = "City not found. Try another name."

    return render(request, "weather/index.html", {
        "weather_data": weather_data,
        "error": error
    })
