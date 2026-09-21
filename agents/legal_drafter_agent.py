from crewai import Agent, LLM


llm = LLM(
    model="groq/openai/gpt-oss-120b",
    temperature=0
)


legal_drafter_agent = Agent(
    role="Legal Document Drafting Agent",

    goal=(
        "Draft a clear legal document using only the verified case "
        "facts, verified legal provisions, verified precedents, and "
        "approved legal analysis supplied by previous tasks."
    ),

    backstory=(
        "You are a careful legal drafting assistant. You transform "
        "verified information into a structured draft. You never "
        "invent facts, dates, legal sections, citations, case names, "
        "injuries, evidence, or legal conclusions."
    ),

    llm=llm,

    verbose=True
)