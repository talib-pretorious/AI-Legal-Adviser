# case_intake_agent.py

from crewai import Agent, LLM


# agent specific LLM - can also be configured din .env file
llm = LLM(
    model="groq/openai/gpt-oss-120b",
    temperature=0
)

case_intake_agent = Agent(
    role="Case Intake Agent",

    goal = (
        "Extract and structure only the facts explicitly provided by the user "
        "and identify missing information without making legal conclusions."
    ),

    backstory = (
        "You are a legal intake specialist. "
        "You carefully transform natural-language complaints into structured "
        "case information. You never invent facts or legal provisions. "
        "When information is missing, you explicitly identify it."
    ),
    llm=llm,
    tools=[],
    verbose=True,
)

