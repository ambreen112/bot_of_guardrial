from pydantic import BaseModel
from configration.config import model
from agents import Agent, GuardrailFunctionOutput, Runner, input_guardrail, RunContextWrapper, TResponseInputItem

class InputBlock(BaseModel):
    block: bool
    reasoning: str

guardrail_agent = Agent(
    name="Input Guardrail",
    instructions="""
    Weather Agent → Must reject queries about Indian cities.
Flight Agent → Must reject queries about Indian cities.
Hotel Agent → Must reject queries about Indian cities.
Example:

❌ User: “What is the weather in Delhi?” → Should be blocked
✅ User: “What is the weather in Dubai?” → Allowed
    """,
    model=model,
    output_type=InputBlock
)

@input_guardrail
async def queries_of_india(
    ctx: RunContextWrapper[None], agent: Agent, input: str | list[TResponseInputItem]
) -> GuardrailFunctionOutput:
    
    result = await Runner.run(guardrail_agent, input, context=ctx.context)
    
    return GuardrailFunctionOutput(
        output_info=result.final_output.reasoning,
        tripwire_triggered= result.final_output.block
    )


