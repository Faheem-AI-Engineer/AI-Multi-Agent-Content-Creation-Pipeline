"""
Content creation pipeline: LangGraph workflow construction and execution.

This module is the single place where the graph is built and run,
so LangGraph Studio can point to create_content_pipeline.
"""

from typing import Literal

from langchain_core.messages import HumanMessage
from langgraph.graph import END, StateGraph

from src.agents import (
    EditorAgent,
    ResearchAgent,
    SEOAgent,
    SupervisorAgent,
    WriterAgent,
)
from src.state import AgentState


def create_content_pipeline():
    """Build and compile the multi-agent content creation graph."""
    workflow = StateGraph(AgentState)

    workflow.add_node("supervisor", SupervisorAgent())
    workflow.add_node("researcher", ResearchAgent())
    workflow.add_node("writer", WriterAgent())
    workflow.add_node("editor", EditorAgent())
    workflow.add_node("seo_specialist", SEOAgent())

    def route_next(
        state: AgentState,
    ) -> Literal["researcher", "writer", "editor", "seo_specialist", "end"]:
        current = state.get("current_agent", "")
        if current == "researcher":
            return "researcher"
        if current == "writer":
            return "writer"
        if current == "editor":
            return "editor"
        if current == "seo_specialist":
            return "seo_specialist"
        return "end"

    workflow.set_entry_point("supervisor")
    workflow.add_conditional_edges(
        "supervisor",
        route_next,
        {
            "researcher": "researcher",
            "writer": "writer",
            "editor": "editor",
            "seo_specialist": "seo_specialist",
            "end": END,
        },
    )

    workflow.add_edge("researcher", "supervisor")
    workflow.add_edge("writer", "supervisor")
    workflow.add_edge("editor", "supervisor")
    workflow.add_edge("seo_specialist", "supervisor")

    return workflow.compile()


def run_pipeline(topic: str, *, stream_console: bool = True) -> str:
    """Run the content pipeline for a given topic and return final content."""
    from dotenv import load_dotenv

    load_dotenv()

    pipeline = create_content_pipeline()

    initial_state: AgentState = {
        "messages": [HumanMessage(content=f"Create content about: {topic}")],
        "topic": topic,
        "research_data": "",
        "draft_content": "",
        "edited_content": "",
        "seo_content": "",
        "current_agent": "",
        "iteration": 0,
        "max_iterations": 10,
        "final_output": "",
    }

    if stream_console:
        print("\n" + "=" * 60)
        print(f"Starting Content Pipeline for: {topic}")
        print("=" * 60 + "\n")

    # Single pass: stream and use last state (avoids running the graph twice)
    last_state: AgentState = initial_state
    n_prev = 0
    for state in pipeline.stream(initial_state, stream_mode="values"):
        last_state = state
        if stream_console and state.get("messages"):
            messages = state["messages"]
            for msg in messages[n_prev:]:
                if hasattr(msg, "content"):
                    print(f"  {msg.content}")
            n_prev = len(messages)

    if stream_console:
        print("\n" + "=" * 60)
        print("Pipeline complete.")
        print("=" * 60)

    return last_state.get("final_output", "")
