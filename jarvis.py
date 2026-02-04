import os
from dotenv import load_dotenv
import google.generativeai as genai
import webbrowser
import datetime
import requests
import re

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel(
    model_name="gemini-2.0-flash",
    system_instruction=(
        "You are JARVIS, a personal assistant. "
        "Reply in one short, simple sentence. "
        "You are created by Ruthvika, not Google."
    )
)

def jarvis_print(text):
    print("JARVIS:", text)

def ai_reply(text):
    try:
        response = model.generate_content(
            text,
            generation_config={
                "temperature": 0.6,
                "max_output_tokens": 40
            }
        )
        return response.text.strip() if response and response.text else "I am not sure how to answer that."
    except Exception as e:
        print("[Gemini Error]", e)
        return "Sorry, I am having trouble thinking right now."
def parse_ai_response(reply):
    try:
        data = json.loads(reply)
        if isinstance(data, dict):
            return data
        return None
    except:
        return None

def get_weather(city="auto:ip"):
    try:
        url = f"http://api.weatherapi.com/v1/current.json?key={os.getenv('WEATHER_API_KEY')}&q={city}"
        data = requests.get(url, timeout=5).json()

        if "error" in data:
            return "I could not find that location."

        temp = data["current"]["temp_c"]
        condition = data["current"]["condition"]["text"]
        city_name = data["location"]["name"]

        return f"The temperature in {city_name} is {temp}°C and it is {condition}."
    except:
        return "Sorry, I could not get the weather."

def is_calculation(text):
    return any(c.isdigit() for c in text) and any(op in text for op in "+-*/x")

def solve_math(text):
    text = text.replace("×", "*").replace("x", "*")
    cleaned = "".join(c for c in text if c in "0123456789+-*/.")

    try:
        return f"{cleaned} = {float(eval(cleaned))}"
    except:
        return None

def handle_fixed_commands(command):
    command = command.lower()

    if "your name" in command:
        return "My name is Jarvis."

    if "who created you" in command:
        return "Miss Ruthvika created me."

    if command in ("bye", "exit", "quit"):
        return "exit"
    
    if command in ("hello", "hey", "hi",):
        return "Hello! How can I assist you?"

    if "open youtube" in command:
        webbrowser.open("https://youtube.com")
        return "Opening YouTube."

    if "open google" in command:
        webbrowser.open("https://google.com")
        return "Opening Google."

    if "open chrome" in command:
        os.system("start chrome")
        return "Opened Chrome."

    if "open notepad" in command:
        os.system("start notepad")
        return "Opened Notepad."

    if "open file" in command or "open file explorer" in command:
        os.system("start explorer")
        return "Opened File Explorer."

    if "open calculator" in command or "open calc" in command:
        os.system("start calc")
        return "Opened Calculator."

    if "open vscode" in command or "open visual studio code" in command:
        os.system("code")
        return "Opened Visual Studio Code."

    if "open settings" in command:
        os.system("start ms-settings:")
        return "Opened Settings."

    if "open control panel" in command:
        os.system("control")
        return "Opened Control Panel."
    
    if "date" in command and "time" in command:
        datetoday = datetime.date.today().strftime("%A, %d %B %Y.")
        timenow = datetime.datetime.now().strftime("%I:%M %p.")
        return f"Today is {datetoday} and time is {timenow}"

    if "time" in command:
        return datetime.datetime.now().strftime("The time is %I:%M %p.")

    if "date" in command:
        return datetime.date.today().strftime("Today is %A, %d %B %Y.")


    if "weather" in command:
        words = command.split()
        if "in" in words:
            return get_weather(words[words.index("in") + 1])
        return get_weather()

    if is_calculation(command):
        result = solve_math(command)
        if result:
            return result

    if command.startswith("search"):
        query = command.replace("search", "").strip()
        webbrowser.open(f"https://google.com/search?q={query}")
        return f"Searching {query}."

    if command.startswith("play") and "youtube" in command:
        query = command.replace("play", "").replace("on youtube", "").strip()
        webbrowser.open(f"https://youtube.com/results?search_query={query}")
        return f"Playing {query} on YouTube."

    return None

jarvis_print("Jarvis Activated.")

while True:
    user_input = input("You: ").strip()
    if not user_input:
        continue

    fixed = handle_fixed_commands(user_input)

    if fixed == "exit":
        jarvis_print("Goodbye.")
        break

    if fixed:
        jarvis_print(fixed)
    else:
        jarvis_print(ai_reply(user_input))
