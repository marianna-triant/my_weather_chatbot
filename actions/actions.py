# This files contains your custom actions which can be used to run
# custom Python code.
#
# See this guide on how to implement these action:
# https://rasa.com/docs/rasa/custom-actions


# This is a simple example for a custom action which utters "Hello World!"

# from typing import Any, Text, Dict, List
#
# from rasa_sdk import Action, Tracker
# from rasa_sdk.executor import CollectingDispatcher
#
#
# class ActionHelloWorld(Action):
#
#     def name(self) -> Text:
#         return "action_hello_world"
#
#     def run(self, dispatcher: CollectingDispatcher,
#             tracker: Tracker,
#             domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
#
#         dispatcher.utter_message(text="Hello World!")
#
#         return []

from typing import Any, Text, Dict, List
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
from rasa_sdk.events import SlotSet
import requests
import os


api_key = os.getenv("OPENWEATHER_API_KEY")
main_url = "http://api.openweathermap.org/data/2.5/"



def get_weather(city: Text, forecast: bool = False) -> Text:
    if forecast:
        my_url = f'{main_url}forecast?q={city},GR&APPID={api_key}&units=metric&cnt=2'
    else:
        my_url = f'{main_url}weather?q={city},GR&APPID={api_key}&units=metric'
    try:
        response = requests.get(my_url)
        data = response.json()
        if response.status_code != 200:
            return f'Sorry, I was not able to find weather information for {city}.'
        if forecast:
            forecasts = []
            for item in data["list"]:
                date = item["dt_txt"].split(" ")[0]
                temp = item["main"]["temp"]
                desc = item["weather"][0]["description"]
                forecasts.append(f"{date}: {temp}°C, {desc}")
            return "Forecast:\n" + "\n".join(forecasts)
        else:
            temp = data["main"]["temp"]
            desc = data["weather"][0]["description"]
            return f'The current weather in {city} is {temp} °C with {desc}'
    except Exception as e:
        return f'Error fetching weather data: {e}'
    
class ActionGetCurrentWeather(Action):
    def name(self) -> Text:
        return "action_get_current_weather"
    
    def run(self, dispatcher: CollectingDispatcher, 
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        city = tracker.get_slot("city")
        try:
            data_weather = get_weather(city, forecast = False)
            dispatcher.utter_message(text = data_weather)
        except Exception as e:
            dispatcher.utter_message("Sorry i could not fetch weather data for that city")
        return []
    
class ActionGetActivityWeather(Action):
    def name(self) -> Text:
        return "action_get_activity_weather"
    
    def run(self, dispatcher: CollectingDispatcher, 
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        city = tracker.get_slot("city")
    
        try:
            data_weather_forecast = get_weather(city, forecast = True)
            weather_info = data_weather_forecast.lower()
            if "sun" in weather_info or "clear" in weather_info:
                advice = "It will be a wonderful day for your outdoor plan!"
            elif "rain" in weather_info or "storm" in weather_info:
                advice = ("The weather will not be suitable for your activity. You should remain indoors instead.\n"
                     "Suggested indoor activities:\n"
                     "watching a movie\n"
                     "Reading a book\n"
                     "board games\n")
            elif "snow" in weather_info:
                advice = ("It will be dangerous for outdoor activities. Please remain indoors.\n"
                    "Consider these indoor activities instead:\n"
                     "watching a movie\n"
                     "Reading a book\n"
                     "board games\n")
            elif "clouds" in weather_info:
                advice = ("The weather will be acceptable for outdoor plans but not ideal. I would recommend you to continue but be careful!\n"
                    "If you choose to ramain inside, it's a good idea to try indoor activities instead:\n"
                     "watching a movie\n"
                     "Reading a book\n"
                     "board games\n")
            else:
                advice = "Could not fetch weather data."
            dispatcher.utter_message(text = f'{weather_info}\n\nActivity advice: {advice}')
        except Exception as e:
            dispatcher.utter_message(text = 'Sorry i could not fetch the activity recommendations')
        return []
    
class ActionSubscribeNewsletter(Action):
    def name(self) -> Text:
        return "action_subscribe_weather_newsletter"
    
    def run(self, dispatcher: CollectingDispatcher, 
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        city = tracker.get_slot("city")
        email = tracker.get_slot("email")
            
        daily_summary_info =("Temperature values\n"
                           "Chance of rain or snow: Low or high\n"
                           "Wind: gentle breeze or strong wind\n"
                           "Sky: sunny, cloudy or rainy")
        
        dispatcher.utter_message(text=f"Thank you for your subscription!\n\n"
                                 f"You will be receiving the following weather information for {city} every day at {email}. It includes:\n\n"
                                 f"{daily_summary_info}.")
        return []
    

        
        
        
    
    
            
                
    
