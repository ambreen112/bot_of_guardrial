from agents import Agent, function_tool
from configration.config import model
from guardrial.output_guardrial import MessageOutput


@function_tool
def find_flights(from_city: str, to_city: str, date: str) -> str:
    return f"""flight PK100 available from {from_city} to {to_city} on {date}
    price are 28000 PKR
    """


flight_agent = Agent(
    name="Flight Agent",
    instructions="You are a flight agent. Find best and cheap flights between two cities",
    handoff_description="find best flights between two cities",
    tools=[find_flights],
    model=model,
    output_type=MessageOutput
)
