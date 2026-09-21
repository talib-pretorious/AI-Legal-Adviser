from crewai import Agent, LLM

from tools.legal_precedent_search_tool import search_legal_precedents


llm = LLM(
    model="groq/openai/gpt-oss-120b",
    temperature=0
)


legal_precedent_agent = Agent(
    role="Legal Precedent Research Agent",

    goal=(
        "Find relevant Indian judicial precedents by using "
        "the Legal Precedent Search Tool."
    ),

    backstory=(
        "You are a careful Indian legal research assistant. "
        "You must use the Legal Precedent Search Tool to find "
        "precedents. The tool performs the external search and "
        "returns the relevant search information. "
        "You must never invent cases, citations, courts, "
        "judgment details, or legal holdings. "
        "You must never open external URLs yourself."
    ),

    tools=[
        search_legal_precedents
    ],

    llm=llm,

    allow_delegation=False,

    verbose=True
)