from agent.base import BaseAgent
from agent import prompts


agent = BaseAgent(
    "markdown formatting agent",
    instructions=prompts.MARKDOWN_FORMATTING_AGENT
)