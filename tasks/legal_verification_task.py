from crewai import Task

from agents.legal_verification_agent import legal_verification_agent


legal_verification_task = Task(
    agent=legal_verification_agent,

    description=(
        "Verify the legal analysis produced by the previous task.\n\n"

        "Check the following:\n"
        "1. Are all stated facts supported by the case intake?\n"
        "2. Are all legal sections supported by retrieved provisions?\n"
        "3. Is the legal text consistent with the retrieved source?\n"
        "4. Are all case names supported by precedent search results?\n"
        "5. Are citations supported by the search results?\n"
        "6. Are the stated legal principles supported by the precedents?\n"
        "7. Has the analysis introduced unsupported assumptions?\n"
        "8. Are important missing facts clearly identified?\n"
        "9. Are there contradictions between the research results and "
        "the legal analysis?\n\n"

        "IMPORTANT RULES:\n"
        "1. Do not create new legal sections.\n"
        "2. Do not create new case names or citations.\n"
        "3. Do not correct unsupported information by guessing.\n"
        "4. If something cannot be verified, mark it as UNVERIFIED.\n"
        "5. Do not add facts that were not supplied by the user.\n"
    ),

    expected_output=(
        "Return valid JSON:\n"
        "{\n"
        '  "verification_status": "PASS or FAIL",\n'
        '  "verified_points": [\n'
        '    "..."\n'
        '  ],\n'
        '  "unverified_points": [\n'
        '    "..."\n'
        '  ],\n'
        '  "unsupported_claims": [\n'
        '    "..."\n'
        '  ],\n'
        '  "missing_information": [\n'
        '    "..."\n'
        '  ],\n'
        '  "recommendations": [\n'
        '    "..."\n'
        '  ]\n'
        "}"
    )
)