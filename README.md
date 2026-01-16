# Weather Assistant Chatbot


## Domain & Motivation
This chatbot operates in the weather domain with main goal to provide real-time weather information. The motivation behind this idea is that individuals often seek weather information for a variety of reasons, which allowed to easily identify three distinct scenarios in which the chatbot fulfills different functions. 


## Interaction Scenarios
The chatbot supports three task-oriented scenarios:
- **Current Weather Information**
  The user asks for the current weather in a specific city.
  The chatbot retrieves real-time data and responds with temperature and weather conditions.
  This scenario addresses the user's need to obtain quick information about the current weather conditions, typically in situations where the user is in a hurry to perform an immediate task.

- **Forecast weather and Activity Advice**
  The user asks whether the weather will be suitable for his planned activities in the next hours.
  Based on weather forecast data, the chatbot applies rule-based reasoning to suggest whether the user can continue with his outdoor plans. If the weather is not suitable, it advises the user to remain indoors and suggests indoor activities.
  This scenario helps the user manage future situations by adjusting their plans accordingly.

- **Weather Newsletter Subscription (Mock Up)**
  The user subscribes to a daily weather summary via email.
  This scenario simulates task execution using predefined responses.
  Satisfies user's need for daily weather information.

It should be noted that the chatbot provides weather information for a predefined set of seven Greek cities.


## Integrated Data Sources
- **OpenWeatherMap API**
  Used to fetch real-time weather and forecast data. 
  The bot returns weather information for:
  A. Current time
  B. The next 6 hours
  The bot stores the user's city input and dynamically generates responses based on API results.
  Other slots, such as activity and email are used to make the interaction with the bot more closely resemble a real conversation. These slots are not utilized during API call.


## Challenges & Solutions
- **Slot filling & entity recognition**
  Challenge: The chatbot initially failed to correctly capture user-provided city and email information.
  Solution: This was addressed by experimenting with different slot mappings (from_text vs from_entity), concluding with the first solution.

- **Error handling**
  Challenge: Error handling for invalid cities or email addresses.
  Solution: Messages were initially added for such cases, but without working effectively when it was tested. The bot still manages other cases, such as API call failures, providing feedback to the user.

- **Designing non-trivial scenarios**
  Challenge: Ensuring that the implemented scenarios were meaningfully distinct and not trivial variations of each other required planning of dialogue goals and system behavior.
  Solution: Each scenario was designed with a different user intent and outcome in mind, satisfying different user goals. It should be noted that all scenarios share a common slot (city), since city information is important in every case.

    
## Setup and Configuration Instructions
The chatbot has been tested on Ubuntu (Windows Subsystem for Linux) with python 3.10. This Python version is necessary to run the chatbot. WSL is strongly recommended for Windows Systems.
First, make sure you have installed this version and then you can follow the steps below:

1) Create and Activate a Virtual Environment (Optional but recommended)
   - python3 -m venv rasa_env
   - source rasa_env/bin/activate (Linux)

2) Install Rasa
   - pip install rasa

3) Clone the Repository
   - git clone https://github.com/marianna-triant/my_weather_chatbot.git
   - cd my_weather_chatbot

4) Set environment Variables
The chatbot uses the OpenWeather API to fetch real-time weather data.
A. Sign up to OpenWeatherMap to create an API key.
B. Create an environment variable with your OpenWeather API key:
   - export OPENWEATHER_API_KEY = "your_api_key_here"
To make this change permanent, add the line above to your ~/.bashrc file

5) Follow these Rasa instructions
   - rasa run actions (in a different terminal)
   - rasa train 
   - rasa shell
   - use the recommended sentences from nlu.yml to interact with the chatbot


## Example Runs
1) Current Weather Information:
   - User: I'm about to leave. What's the weather at the moment?
   - Bot: For which city?
   - User: Athens
   - Bot: The current weather in Athens is 17.63 °C with broken clouds

2) Forecast Weather and Activity Advises:
   - User: Will the weather be suitable for outdoor plans the next few hours?
   - Bot: For which city?
   - User: Thessaloniki
   - Bot: Great! I would also like to know what activity you are interested in.
   - User: I would like to go for a walk!
   - Bot: Forecast: 2026-01-06: 17.35 °C, light rain
                    2026-01-06: 16.29 °C, scattered clouds
          The weather will not be suitable for your activity. You should remain indoors instead.
          Suggested indoor activities:
          watching a movie
          Reading a book
          board games

3) Weather Newsletter subscription
   - User: I would like to receive daily weather notifications.
   - Bot: For which city?
   - User: Ioannina
   - Bot: Please provide your email.
   - User: test@gmail.com
   - Bot: Thank you for your subscription!
          You will be receiving the following weather information for Ioannina every day at test@gmail.com. It includes:
          Temperature values
          Chance of rain or snow: Low or high
          Wind: gentle breeze or strong wind
          Sky: sunny, cloudy or rainy.
          
     
