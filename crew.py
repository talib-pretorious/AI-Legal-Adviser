import crewai.llms.cache as _crewai_cache

# Fix CrewAI + Groq cache_breakpoint incompatibility
_crewai_cache.mark_cache_breakpoint = lambda msg: msg


from crewai import Crew, Process

from agents.case_intake_agent import case_intake_agent
from agents.legal_provision_agent import ipc_section_agent
from agents.legal_precedent_agent import legal_precedent_agent
from agents.legal_analysis_agent import legal_analysis_agent
from agents.legal_verification_agent import legal_verification_agent
from agents.legal_drafter_agent import legal_drafter_agent

from tasks.case_intake_task import case_intake_task
from tasks.ipc_section_task import ipc_section_task
from tasks.legal_precedent_task import legal_precedent_task
from tasks.legal_analysis_task import legal_analysis_task
from tasks.legal_verification_task import legal_verification_task
from tasks.legal_drafter_task import legal_drafter_task


legal_assistant_crew = Crew(
    agents=[
        case_intake_agent,
        ipc_section_agent,
        legal_precedent_agent,
        legal_analysis_agent,
        legal_verification_agent,
        legal_drafter_agent
    ],
    tasks=[
        case_intake_task,
        ipc_section_task,
        legal_precedent_task,
        legal_analysis_task,
        legal_verification_task,
        legal_drafter_task
    ],
    process=Process.sequential,
    verbose=True
)