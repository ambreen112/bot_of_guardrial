from agents import Agent, function_tool
from configration.config import model


@function_tool
def find_weather(city: str) -> str:
    return f"""{city} temperature is 35 degree"""


weather_agent = Agent(
    name="WeatherAgent",
    instructions="""
    You are a weather agent. 
    - Always call the tool 'find_weather' with the provided city.
    - Return ONLY the tool output in MessageOutput format.
    """,
    handoff_description="Get the weather of provided city",
    tools=[find_weather],
    model=model,
  
)
