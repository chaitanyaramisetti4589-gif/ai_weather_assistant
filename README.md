# 🌤️ AI Weather Assistant

An AI-powered Weather Assistant built with **Python**, **Google Gemini**, and the **OpenWeatherMap API**. The application fetches real-time weather information for any city and uses Gemini AI to generate personalized weather advice, clothing recommendations, outdoor activity suggestions, and travel tips.

---
## 📸 Demo

<img width="1067" height="313" alt="Screenshot 2026-07-14 153737" src="https://github.com/user-attachments/assets/8d799033-3274-4ca4-8f5e-8d0162695f3c" />

---
## 🚀 Features

- 🌍 Search weather by city name
- 🌡️ Fetch real-time weather data
- ☁️ Display weather condition
- 💧 Show humidity
- 💨 Display wind speed
- 🤖 AI-generated weather summary
- 👕 Clothing recommendations
- 🚶 Outdoor activity suggestions
- 🚗 Travel advice
- ❌ Handles invalid city names gracefully

---

## 🛠️ Tech Stack

- Python 3
- Google Gemini API
- OpenWeatherMap API
- Requests Library

---

## 📂 Project Structure

```
ai-weather-assistant/
│
├── main.py
├── README.md
├── .env.example
└── .gitignore
```

---

## ⚙️ How It Works

```
User
   │
   ▼
Enter City Name
   │
   ▼
OpenWeatherMap API
   │
   ▼
Fetch Weather Data
   │
   ▼
Extract Important Details
   │
   ▼
Google Gemini
   │
   ▼
Generate Personalized Weather Advice
   │
   ▼
Display Results
```

---

## 📥 Sample Input

```text
Enter the city: Vijayawada
```

---

## 📤 Sample Output

```text
📍 City: Vijayawada
🌡 Temperature: 38.27°C
☁ Condition: Clouds
💧 Humidity: 29%
💨 Wind Speed: 7.05 m/s

🌤 Weather Summary:
Vijayawada is experiencing hot weather with cloudy skies and a light breeze.

👕 Clothing:
Wear loose, light-colored cotton clothes to stay comfortable.

🚶 Outdoor Activity:
Avoid strenuous outdoor activities during peak afternoon hours. Evening walks are recommended.

🚗 Travel Warning:
Be cautious of strong winds and stay hydrated while traveling.
```

---

## 💡 AI Features

The AI analyzes live weather data and provides:

- Weather summary
- Clothing suggestions
- Outdoor activity recommendations
- Travel warnings
- Easy-to-understand natural language advice

---

## 🧠 Concepts Covered

- API Integration
- REST APIs
- JSON Parsing
- Prompt Engineering
- Google Gemini API
- AI + External Tool Integration
- Python Requests Library

---

## 🔧 Installation

### Clone the repository

```bash
git clone https://github.com/your-username/ai-weather-assistant.git
```

### Navigate to the project

```bash
cd ai-weather-assistant
```

### Install dependencies

```bash
pip install requests google-genai python-dotenv
```

### Create a `.env` file

```env
GEMINI_API_KEY=your_gemini_api_key
OPENWEATHER_API_KEY=your_openweather_api_key
```

### Run the application

```bash
python main.py
```

---

## 📸 Screenshots

### Weather Report

> Add a screenshot of the CLI output here.

---

## 🔮 Future Improvements

- 5-day weather forecast
- Voice input
- Multi-language support
- Weather history
- Weather alerts
- GUI version using Tkinter
- Streamlit web application
- Automatic location detection

---

## 🎯 Learning Outcomes

This project demonstrates how to:

- Work with external APIs
- Parse JSON responses
- Integrate Google Gemini with real-world data
- Build AI-powered CLI applications
- Generate contextual responses using LLMs

---

## 👨‍💻 Author

**Chaitanya Ramisetti**

AI Engineering & AI Automation Enthusiast

GitHub: https://github.com/chaitanyaramisetti4589-gif

---

⭐ If you found this project useful, consider giving it a star!
