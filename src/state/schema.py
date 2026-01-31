"""
Graph state schema for the content creation pipeline.

Centralizes all state fields and reducers used by LangGraph.
"""

import operator
from typing import Annotated, List, TypedDict

from langchain_core.messages import BaseMessage


class AgentState(TypedDict, total=False):
    """State passed between agents in the multi-agent pipeline."""

    messages: Annotated[List[BaseMessage], operator.add]
    topic: str
    research_data: str
    draft_content: str
    edited_content: str
    seo_content: str
    current_agent: str
    iteration: int
    max_iterations: int
    final_output: str
