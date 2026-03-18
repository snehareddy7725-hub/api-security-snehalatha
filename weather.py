import os 
from dotenv import load_dotenv
load_dotenv()
API_KEY=os.getenv("API_KEY")
import requests
city=input("Enter city name: ").strip()
url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}"
# User location data (city) is not logged to protect privacy and comply with data protection principles
response=requests.get(url)
if response.status_code==200:
    data=response.json()
    print(data)
elif response.status_code==429:
    print("Rate limit exceeded. please try again later")
else:
    print(f" Error: {response.status_code}")
