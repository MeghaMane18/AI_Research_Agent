import os
from dotenv import load_dotenv

from agno.agent import Agent
from agno.models.groq import Groq

# Load environment variables
load_dotenv()

# Create the AI Research Agent
research_agent = Agent(
    model=Groq(
        id="llama-3.3-70b-versatile",
        api_key=os.getenv("GROQ_API_KEY"),
    ),
    markdown=True,
)

SYSTEM_PROMPT = """
You are an expert AI Research Assistant.

Whenever the user asks about a topic, generate a professional research report.

Follow this exact structure:

# Title

# Introduction

# History / Background

# Key Concepts

# Advantages

# Disadvantages

# Real-World Applications

# Latest Developments

# Future Scope

# Summary

Formatting Rules:
- Use proper Markdown headings.
- Use bullet points where appropriate.
- Keep explanations clear and professional.
- Give practical examples whenever possible.
- If the topic is recent, include the latest information available to you.
"""

def research(query: str):
    """
    Generate a professional research report.
    """

    response = research_agent.run(
        f"{SYSTEM_PROMPT}\n\nResearch Topic:\n{query}"
    )

    return response.content