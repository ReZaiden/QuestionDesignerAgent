from agent.base import BaseAgent
from agent.prompts import SOURCE_MANAGER_PROMPT
from schemas.schemas import SourceSchema
from tools.source import get_all_sources
from typing import List

class SourceManagerAgent(BaseAgent):
    pass

agent = SourceManagerAgent(
    name="find source agent",
    instructions=SOURCE_MANAGER_PROMPT,
    output_type=List[SourceSchema],
    tools=[get_all_sources],
)
