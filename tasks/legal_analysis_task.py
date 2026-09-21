from crewai import Task

from agents.legal_analysis_agent import legal_analysis_agent


legal_analysis_task = Task(
    agent=legal_analysis_agent,

    description=(
        "Analyze the case using ONLY the information produced by "
        "the previous tasks.\n\n"

        "Perform the following:\n"
        "1. Summarize the legally relevant facts.\n"
        "2. Identify which retrieved legal provisions appear relevant.\n"
        "3. Explain how the facts relate to those provisions.\n"
        "4. Consider the retrieved judicial precedents.\n"
        "5. Explain whether the precedents support the analysis.\n"
        "6. Identify missing facts that could affect the analysis.\n"
        "7. Identify uncertainties or limitations.\n\n"

        "IMPORTANT RULES:\n"
        "1. Do not invent facts.\n"
        "2. Do not invent legal provisions.\n"
        "3. Do not introduce section numbers that were not retrieved.\n"
        "4. Do not invent case names or citations.\n"
        "5. Do not fabricate legal principles.\n"
        "6. Do not state that the user is definitely guilty or innocent.\n"
        "7. Do not claim that an offence is definitely established.\n"
        "8. This is preliminary legal analysis, not a final legal opinion.\n"
    ),

    expected_output=(
        "Return valid JSON:\n"
        "{\n"
        '  "case_summary": "...",\n'
        '  "relevant_provisions": [\n'
        '    {\n'
        '      "section": "...",\n'
        '      "reason": "..."\n'
        '    }\n'
        '  ],\n'
        '  "precedent_analysis": [\n'
        '    {\n'
        '      "case_name": "...",\n'
        '      "relevance": "..."\n'
        '    }\n'
        '  ],\n'
        '  "legal_reasoning": "...",\n'
        '  "missing_information": "...",\n'
        '  "uncertainties": "...",\n'
        '  "overall_assessment": "..."\n'
        "}"
    )
)