from crewai import Task

from agents.legal_provision_agent import ipc_section_agent
from tasks.case_intake_task import case_intake_task


ipc_section_task = Task(

    agent=ipc_section_agent,

    context=[case_intake_task],

    description=(
        "Using the case information from the previous task, "
        "identify potentially relevant provisions of the "
        "Bharatiya Nyaya Sanhita, 2023.\n\n"

        "You MUST use the Legal Provision Search Tool.\n\n"

        "The Legal Provision Search Tool uses the official BNS "
        "knowledge base.\n\n"

        "IMPORTANT RULES:\n"
        "1. Actually execute the Legal Provision Search Tool.\n"
        "2. Do not simulate a tool call.\n"
        "3. Do not output tool-call JSON.\n"
        "4. Do not use IPC provisions.\n"
        "5. Do not rely on your pretrained legal knowledge.\n"
        "6. Use only provisions returned by the tool.\n"
        "7. Do not invent section numbers.\n"
        "8. Do not invent legal text.\n"
        "9. Explain the possible relevance of each retrieved provision.\n"
        "10. Clearly state that the result is preliminary.\n"
    ),

    expected_output=(
        "Return the retrieved BNS provisions in this format:\n\n"

        "{\n"
        '  "act": "Bharatiya Nyaya Sanhita, 2023",\n'
        '  "provisions": [\n'
        "    {\n"
        '      "section": "...",\n'
        '      "section_title": "...",\n'
        '      "chapter": "...",\n'
        '      "chapter_title": "...",\n'
        '      "content": "...",\n'
        '      "source": "India Code",\n'
        '      "relevance": "..."\n'
        "    }\n"
        "  ],\n"
        '  "assessment": "Preliminary assessment only."\n'
        "}"
    )
)