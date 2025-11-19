from openai import AsyncOpenAI
from agents import Agent, OpenAIChatCompletionsModel, Runner, trace
from agents import set_tracing_export_api_key
from utils.config import Config

from typing import List

class BaseAgent:
    """
    Base Agent class for manage multiple agents with different api_key, base_url and models
    """
    def __init__(self, name:str, instructions:str, api_key:str=None, base_url:str=None, model:str=None, tools:List=[], handoffs:List=[], handoff_description:str=None, output_type=None):
        self.name = name
        self.api_key = api_key if api_key else Config.AI_API_KEY
        self.base_url = base_url if base_url else Config.AI_BASE_URL
        self.model = model if model else Config.AI_MODEL
        self.instructions = instructions
        self.tools = tools
        self.handoffs = handoffs
        self.handoff_description = handoff_description
        self.output_type = output_type
        self.agent = None
        self.client = None
        self.initialize()

    def initialize(self):
        """
        Initialize the agent
        """
        self.client = AsyncOpenAI(api_key=self.api_key, base_url=self.base_url)
        model = OpenAIChatCompletionsModel(model=self.model, openai_client=self.client)
        self.agent = Agent(name=self.name, model=model, instructions=self.instructions, tools=self.tools, handoffs=self.handoffs, handoff_description=self.handoff_description, output_type=self.output_type)
        set_tracing_export_api_key(self.api_key)

    async def run(self, message:str):
        """
        Run the agent
        """
        with trace(self.name):
            result = await Runner.run(self.agent, message)
            return result.final_output
