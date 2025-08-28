from agents import Runner, RunConfig
from agent.triage_agent import triage_agent
from guardrial.input_guardrial import queries_of_india
from guardrial.output_guardrial import queries_of_us
from configration.config import model

# --- Run-level config ---
run_config = RunConfig(
    model=model,
    input_guardrails=[queries_of_india],   # Global block (India)
    output_guardrails=[queries_of_us]      # Global block (US weather/hotel/flight)
)

# --- Example Run ---
user_input = "weather of Los Angeles"

result = Runner.run_sync(
    starting_agent=triage_agent,   # This agent also has its own guardrails
    input=user_input,
    run_config=run_config
)

print("\n=== USER ANSWER ===")
print(result.final_output)
