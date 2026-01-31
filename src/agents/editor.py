"""Editor agent: reviews and improves content quality."""

from langchain_core.messages import AIMessage, HumanMessage
from langchain_openai import ChatOpenAI

from src.config import get_settings
from src.state import AgentState


class EditorAgent:
    """Reviews and improves content quality."""

    def __init__(self):
        settings = get_settings()
        self.llm = ChatOpenAI(
            model=getattr(settings, "default_model", "gpt-4o-mini"),
            temperature=getattr(settings, "editor_temperature", 0.3),
        )

    def __call__(self, state: AgentState) -> dict:
        draft = state["draft_content"]

        editing_prompt = f"""
        You are a professional editor. Review and improve the following draft content:

        {draft}

        Your tasks:
        1. Fix any grammar or spelling errors
        2. Improve sentence structure and flow
        3. Enhance clarity and readability
        4. Ensure consistent tone and style
        5. Strengthen weak arguments or sections
        6. Add transitions between sections

        Return the fully edited and improved content.
        """

        response = self.llm.invoke([HumanMessage(content=editing_prompt)])

        return {
            "edited_content": response.content,
            "messages": [AIMessage(content="[Editor] Content edited and polished")],
        }
