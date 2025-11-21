from agent.base import BaseAgent
from agent.prompts import USER_REQUEST_PROMPT
from schemas.schemas import UserRequestSchema

class UserRequestAgent(BaseAgent):
    pass

agent = UserRequestAgent(
    name="user request agent",
    instructions=USER_REQUEST_PROMPT,
    output_type=UserRequestSchema
)
