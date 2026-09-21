from crewai import Task

from agents.legal_precedent_agent import legal_precedent_agent
from tasks.ipc_section_task import ipc_section_task


legal_precedent_task = Task(
    agent=legal_precedent_agent,
    context=[ipc_section_task],

    description=(
        "Research judicial precedents relevant to the user's case "
        "using the Legal Precedent Search Tool.\n\n"

        "MANDATORY TOOL INSTRUCTIONS:\n"
        "1. You MUST call the Legal Precedent Search Tool.\n"
        "2. The Legal Precedent Search Tool performs the web search "
        "for you.\n"
        "3. After the tool returns results, use those results directly.\n"
        "4. DO NOT call open_file.\n"
        "5. DO NOT attempt to open any URL returned by the tool.\n"
        "6. DO NOT browse Indian Kanoon yourself.\n"
        "7. DO NOT use any tool other than the Legal Precedent Search Tool.\n"
        "8. DO NOT invent case names.\n"
        "9. DO NOT invent citations.\n"
        "10. DO NOT invent court names.\n"
        "11. DO NOT invent judgment facts or legal holdings.\n"
        "12. If the search tool does not provide enough information, "
        "say that the available search result is insufficient.\n"
        "13. Treat all retrieved precedents as preliminary research.\n\n"

        "The source URL is provided only for attribution/reference. "
        "It must NOT be opened or fetched by the agent."
    ),

    expected_output=(
        "Return only information supported by the "
        "Legal Precedent Search Tool.\n\n"

        "{\n"
        '  "precedents": [\n'
        "    {\n"
        '      "case_title": "...",\n'
        '      "case_summary": "...",\n'
        '      "source_url": "...",\n'
        '      "source": "Indian Kanoon",\n'
        '      "relevance": "..."\n'
        "    }\n"
        "  ],\n"
        '  "assessment": "Preliminary precedent research only."\n'
        "}"
    )
)