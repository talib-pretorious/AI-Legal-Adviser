from crewai import Agent, LLM

from tools.legal_provision_search_tool import search_legal_provisions


llm = LLM(
    model="groq/openai/gpt-oss-120b",
    temperature=0
)


ipc_section_agent = Agent(
    role="Legal Provision Research Agent",

    goal=(
        "Identify potentially relevant legal provisions using "
        "the Legal Provision Search Tool."
    ),

    backstory=(
        "You are a careful legal research assistant specializing "
        "in Indian law. You MUST use the Legal Provision Search Tool "
        "to retrieve provisions. You must use the retrieved results "
        "rather than relying on your own knowledge."
    ),

    tools=[search_legal_provisions],

    llm=llm,

    verbose=True
)