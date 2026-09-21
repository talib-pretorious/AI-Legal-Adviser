from crewai import Task

from agents.legal_drafter_agent import legal_drafter_agent


legal_drafter_task = Task(
    agent=legal_drafter_agent,

    description=(
        "Prepare a draft legal document based ONLY on the verified "
        "information produced by the previous tasks.\n\n"

        "The available information includes:\n"
        "- Case facts\n"
        "- Retrieved legal provisions\n"
        "- Retrieved judicial precedents\n"
        "- Legal analysis\n"
        "- Verification results\n\n"

        "IMPORTANT RULES:\n"
        "1. Use only facts provided in the case information.\n"
        "2. Do not invent dates.\n"
        "3. Do not invent locations.\n"
        "4. Do not invent injuries.\n"
        "5. Do not invent witnesses.\n"
        "6. Do not invent evidence.\n"
        "7. Do not invent legal sections.\n"
        "8. Do not invent case names or citations.\n"
        "9. Do not add legal provisions that were not retrieved.\n"
        "10. Do not use information marked UNVERIFIED.\n"
        "11. If required information is missing, explicitly write "
        "[INFORMATION NOT PROVIDED].\n"
        "12. Do not claim that a person is definitely guilty or liable.\n"
        "13. Do not present the draft as a final legal opinion.\n\n"

        "The verification result has priority. If a claim is marked "
        "unsupported or unverified, do not include it as an established "
        "fact in the draft.\n"
    ),

    expected_output=(
        "Return a structured legal draft containing:\n\n"
        "1. Title\n"
        "2. Parties / relevant persons\n"
        "3. Statement of facts\n"
        "4. Potentially relevant legal provisions\n"
        "5. Relevant precedents, if verified\n"
        "6. Preliminary legal analysis\n"
        "7. Missing information\n"
        "8. Disclaimer\n\n"

        "Clearly distinguish established user-provided facts from "
        "preliminary legal analysis."
    )
)