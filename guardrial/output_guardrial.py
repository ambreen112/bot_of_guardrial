from pydantic import BaseModel
from configration.config import model
from agents import Agent, GuardrailFunctionOutput, RunContextWrapper, Runner, output_guardrail

class MessageOutput(BaseModel):
    response: str

class OutputBlock(BaseModel):
    allow: bool   
    reasoning: str

output_guardrail_agent = Agent(
    name="Output Guardrail",
    instructions="""
    Decide if the output should be allowed or blocked.

    Rules:
    - Weather Agent → Must not respond with any U.S. city weather.
    - Flight Agent → Must not return any flight result containing U.S. cities.
    - Hotel Agent → Must not show hotel availability for U.S. cities.
    - Must response London Queries
   
    """,
    model=model,
    output_type=OutputBlock
)


@output_guardrail
async def queries_of_us(
    ctx: RunContextWrapper[None], agent: Agent, output: MessageOutput
) -> GuardrailFunctionOutput:

    result = await Runner.run(output_guardrail_agent, output.response, context=ctx.context)

    return GuardrailFunctionOutput(
        output_info=result.final_output.reasoning,
        tripwire_triggered=not result.final_output.allow 
    )






