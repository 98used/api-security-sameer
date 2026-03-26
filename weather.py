import os
import requests
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("WEATHER_API_KEY")
url = "https://api.someweatherurl/weather"
params ={
    "api_key":api_key
}
try:
    response = requests.get(url,params=params)
    if response.status_code==200:
        print(response.status_code)
        city = response.json().get("city")
        # print(f"Fetching weather for: {city}...") donot use this lin because location data is sensitve
    elif response.status_code==429:
        print("system is working please try again in a moment")
    else:
        print(f"error occured with status code {response.status_code}")
except Exception as e:
    print(f"found exception \n {e}")