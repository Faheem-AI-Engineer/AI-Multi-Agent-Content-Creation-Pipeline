"""Research agent: gathers and synthesizes information on a topic."""

from langchain_core.messages import AIMessage, HumanMessage
from langchain_openai import ChatOpenAI

from src.config import get_settings
from src.state import AgentState
from src.tools import get_search_tool


class ResearchAgent:
    """Gathers and synthesizes information on the given topic."""

    def __init__(self):
        settings = get_settings()
        self.llm = ChatOpenAI(
            model=getattr(settings, "default_model", "gpt-4o-mini"),
            temperature=getattr(settings, "researcher_temperature", 0.3),
        )
        self.search_tool = get_search_tool()

    def __call__(self, state: AgentState) -> dict:
        topic = state["topic"]
        search_results = self.search_tool.invoke(topic)

        synthesis_prompt = f"""
        You are a research specialist. Analyze and synthesize the following search results
        about '{topic}' into a comprehensive research summary.

        Search Results:
        {search_results}

        Provide:
        1. Key findings and facts
        2. Important statistics
        3. Expert opinions
        4. Current trends
        5. Recommended content angles
        """

        response = self.llm.invoke([HumanMessage(content=synthesis_prompt)])

        return {
            "research_data": response.content,
            "messages": [AIMessage(content=f"[Researcher] Research completed on '{topic}'")],
        }
