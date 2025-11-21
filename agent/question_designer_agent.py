from agent.base import BaseAgent
from agent.prompts import QUESTION_DESIGNER_PROMPT
from schemas.schemas import QuestionSchema
from typing import List
from tools.source import file_search

class QuestionDesignerAgent(BaseAgent):
    pass

agent = QuestionDesignerAgent(
    name="question designer agent",
    instructions=QUESTION_DESIGNER_PROMPT,
    output_type=List[QuestionSchema],
    tools=[file_search()]
)
