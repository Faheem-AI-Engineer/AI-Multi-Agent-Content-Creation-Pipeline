"""SEO agent: optimizes content for search engines."""

from langchain_core.messages import AIMessage, HumanMessage
from langchain_openai import ChatOpenAI

from src.config import get_settings
from src.state import AgentState
from src.tools import analyze_seo_keywords


class SEOAgent:
    """Optimizes content for search engines."""

    def __init__(self):
        settings = get_settings()
        self.llm = ChatOpenAI(
            model=getattr(settings, "default_model", "gpt-4o-mini"),
            temperature=getattr(settings, "seo_temperature", 0.3),
        )

    def __call__(self, state: AgentState) -> dict:
        content = state["edited_content"]
        topic = state["topic"]

        seo_analysis = analyze_seo_keywords.invoke({"content": content, "topic": topic})

        seo_prompt = f"""
        You are an SEO specialist. Optimize the following content for search engines:

        Content:
        {content}

        SEO Analysis:
        {seo_analysis}

        Your tasks:
        1. Optimize the headline for search and clicks
        2. Improve keyword placement naturally
        3. Add a meta description (150-160 characters)
        4. Suggest internal/external linking opportunities
        5. Optimize heading hierarchy (H1, H2, H3)
        6. Add alt text suggestions for potential images

        Return the SEO-optimized content with all improvements.
        """

        response = self.llm.invoke([HumanMessage(content=seo_prompt)])

        return {
            "seo_content": response.content,
            "final_output": response.content,
            "messages": [AIMessage(content="[SEO Specialist] Content optimized for search engines")],
        }
