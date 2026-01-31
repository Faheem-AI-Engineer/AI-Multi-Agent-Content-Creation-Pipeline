"""Search tools for research (e.g. Tavily)."""

from langchain_tavily import TavilySearch

from src.config import get_settings


def get_search_tool():
    """Return a configured Tavily search tool."""
    settings = get_settings()
    return TavilySearch(max_results=getattr(settings, "tavily_max_results", 5))
