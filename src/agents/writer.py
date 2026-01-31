"""Writer agent: creates content from research."""

from langchain_core.messages import AIMessage, HumanMessage
from langchain_openai import ChatOpenAI

from src.config import get_settings
from src.state import AgentState


class WriterAgent:
    """Creates content based on research data."""

    def __init__(self):
        settings = get_settings()
        self.llm = ChatOpenAI(
            model=getattr(settings, "default_model", "gpt-4o-mini"),
            temperature=getattr(settings, "writer_temperature", 0.7),
        )

    def __call__(self, state: AgentState) -> dict:
        topic = state["topic"]
        research = state["research_data"]

        writing_prompt = f"""
        You are an expert content writer. Using the research provided, create a
        comprehensive, engaging article about '{topic}'.

        Research Data:
        {research}

        Requirements:
        1. Create a compelling headline
        2. Write an engaging introduction
        3. Include 3-5 main sections with subheadings
        4. Add relevant examples and data points
        5. Write a strong conclusion with call-to-action
        6. Target length: 800-1200 words
        """

        response = self.llm.invoke([HumanMessage(content=writing_prompt)])

        return {
            "draft_content": response.content,
            "messages": [AIMessage(content="[Writer] Draft content created successfully")],
        }
