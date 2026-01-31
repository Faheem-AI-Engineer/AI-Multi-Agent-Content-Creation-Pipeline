"""Supervisor agent: orchestrates workflow and routes to specialized agents."""

from langchain_core.messages import AIMessage
from langchain_openai import ChatOpenAI

from src.config import get_settings
from src.state import AgentState


class SupervisorAgent:
    """Orchestrates the multi-agent workflow and determines the next agent to run."""

    def __init__(self):
        settings = get_settings()
        self.llm = ChatOpenAI(
            model=getattr(settings, "default_model", "gpt-4o-mini"),
            temperature=getattr(settings, "supervisor_temperature", 0),
        )

    def __call__(self, state: AgentState) -> dict:
        if not state.get("research_data"):
            return {
                "current_agent": "researcher",
                "messages": [AIMessage(content="[Supervisor] Starting research phase...")],
            }
        if not state.get("draft_content"):
            return {
                "current_agent": "writer",
                "messages": [AIMessage(content="[Supervisor] Research complete. Moving to writing phase...")],
            }
        if not state.get("edited_content"):
            return {
                "current_agent": "editor",
                "messages": [AIMessage(content="[Supervisor] Draft complete. Moving to editing phase...")],
            }
        if not state.get("seo_content"):
            return {
                "current_agent": "seo_specialist",
                "messages": [AIMessage(content="[Supervisor] Editing complete. Moving to SEO optimization...")],
            }
        return {
            "current_agent": "complete",
            "messages": [AIMessage(content="[Supervisor] All phases complete. Finalizing output...")],
        }
