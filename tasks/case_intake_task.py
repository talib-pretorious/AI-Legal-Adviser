from crewai import Task
from agents.case_intake_agent import case_intake_agent


case_intake_task = Task(
    agent=case_intake_agent,

    description=(
        "Analyze the user's legal query.\n\n"

        "USER QUERY:\n"
        "{user_input}\n\n"

        "Extract ONLY information explicitly provided by the user.\n\n"

        "IMPORTANT RULES:\n"
        "1. Never invent facts.\n"
        "2. Never assume injuries, weapons, dates, locations, witnesses, "
        "evidence, intent, or property damage.\n"
        "3. If information is missing, write 'Not provided'.\n"
        "4. Do not determine legal sections.\n"
        "5. Do not provide a final legal conclusion.\n"
        "6. Separate facts from allegations.\n"
        "7. Identify important missing information."
    ),

    expected_output=(
        "Return ONLY valid JSON:\n"
        "{\n"
        '  "case_type": "...",\n'
        '  "legal_domain": "...",\n'
        '  "facts": ["..."],\n'
        '  "allegations": ["..."],\n'
        '  "relevant_entities": ["..."],\n'
        '  "jurisdiction": "...",\n'
        '  "missing_information": ["..."]\n'
        "}"
    )
)