"""
Entry point for the Multi-Agent Content Creation Pipeline.

Run directly: python main.py
Or import: from src.graph import run_pipeline, create_content_pipeline

LangGraph Studio uses main.py:create_content_pipeline to load the graph.
"""

from src.graph import create_content_pipeline, run_pipeline

DEFAULT_TOPIC = "Best practices for building AI agents with LangGraph"

if __name__ == "__main__":
    result = run_pipeline(DEFAULT_TOPIC, stream_console=True)
    print("\nFinal content:\n")
    print(result)
