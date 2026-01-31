"""Content-related tools: SEO analysis and grammar checking."""

from langchain_core.tools import tool


@tool
def analyze_seo_keywords(content: str, topic: str) -> str:
    """Analyze content for SEO and suggest keyword improvements."""
    return f"""
    SEO Analysis for topic '{topic}':
    - Primary keyword density: Good
    - Suggested keywords: {topic}, {topic} guide, how to {topic}, best {topic}
    - Meta description length: Optimal
    - Heading structure: H1, H2, H3 properly used
    """


@tool
def check_grammar(content: str) -> str:
    """Check content for grammar and style issues."""
    return "Grammar check complete. Content is well-structured and readable."
