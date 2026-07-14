import requests
from google import genai
from dotenv import load_dotenv
load_dotenv()
import os
ai_api_key=os.getenv("GEMINI_API_KEY")
client=genai.Client(api_key=ai_api_key)
api_key="3002239e7becf0f9865652a56562705f"
city=input("Enter the city: ")
weather_data=requests.get(f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric")
data=weather_data.json()
print(f"📍 City: {data['name']}")
print(f"🌡 Temperature: {data['main']['temp']}°C")
print(f"☁ Condition: {data['weather'][0]['main']}")
print(f"💧 Humidity: {data['main']['humidity']}%")
print(f"💨 Wind Speed: {data['wind']['speed']} m/s")
interaction=client.interactions.create(
    model="gemini-3.5-flash",
    input=f"You are a friendly weather assistant.Current Weather:City: {data['name']}Temperature: {data['main']['temp']}°C Condition: {data['weather'][0]['main']} Humidity: {data['main']['humidity']}% Wind Speed: {data['wind']['speed']}m/s Provide:  🌤  Weather Summary 👕 Clothing 🚶 Outdoor Activity 🚗 Travel Warning  Do not use Markdown. Do not use ** symbols. Use plain text only include the emojis provided. Keep the response under 100 words."
)
print(interaction.output_text)
