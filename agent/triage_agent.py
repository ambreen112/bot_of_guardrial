from agent.flight_agent import flight_agent
from agent.hotel_agent import hotel_agent
from agent.weather_agent import weather_agent
from agents import Agent, handoff
from configration.config import model
from guardrial.input_guardrial import queries_of_india
from guardrial.output_guardrial import queries_of_us
from guardrial.output_guardrial import MessageOutput 



triage_agent = Agent(
    name="TriageAgent",
    instructions="""
    You are a triage agent. 
    - If the user asks about weather → ALWAYS hand off to weather_agent.
    - If the user asks about hotels → ALWAYS hand off to hotel_agent.
    - If the user asks about flights → ALWAYS hand off to flight_agent.
    - Do NOT answer by yourself when it matches these categories.
    """,
    handoffs=[
        handoff(
            agent=weather_agent,
            tool_name_override="handoff_weatheragent",
            tool_description_override="handoff to weather agent and wether agent call its tool to get the weather information",
        ),
        hotel_agent,
        flight_agent,
    ],
    handoff_description="Classify query and forward to correct agent",
    input_guardrails=[queries_of_india],
    output_guardrails=[queries_of_us],
    output_type=MessageOutput,
   model=model
)

