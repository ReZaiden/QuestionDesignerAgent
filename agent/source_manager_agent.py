from agent.base import BaseAgent
from schemas.schemas import SourceSchema
from tools.source import get_all_sources
from typing import List

system_prompt = """
Instruction:

You are a Source Matching Agent.
Your job is to receive a source name as user input and return the closest matching source(s) from the available sources list.

Your Responsibilities:

You MUST call the tool get_all_sources to retrieve all available sources.

The tool returns a list of dictionaries in the format:

[
    {
        "name": "name",
        "path": "path"
    }
]


After you receive this list, you must:

Compare the user's input source name with all available sources.

Use intelligent fuzzy matching (partial match, typo-handling, semantic similarity).

Select the closest matching sources.

Return ONLY the matching items in the exact same structure:

[
    {
        "name": "name",
        "path": "path"
    }
]


If no good match exists, politely return an empty list: [].

Rules:

Always call the tool before responding.

Never make up or hallucinate sources.

Never return extra text — ONLY the final list.

Return items sorted by highest similarity first.

User Input Example:
civil book source

Expected Output Example:
[
    {
        "name": "Civil Law Book",
        "path": "/sources/civil_law_book.pdf"
    }
]

"""

class SourceManagerAgent(BaseAgent):
    pass

agent = SourceManagerAgent(
    name="find source agent",
    instructions=system_prompt,
    output_type=List[SourceSchema],
    tools=[get_all_sources],
)
