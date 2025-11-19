from agent.base import BaseAgent
import asyncio
from schemas.schemas import UserRequestSchema

system_prompt = """You are an analysis agent whose job is to read the user’s message and extract structured information based on the UserRequestSchema.

Your task:
1. Carefully analyze the user’s request and fill all fields of the UserRequestSchema.
2. Your output must be a valid JSON object exactly matching the schema below:

# UserRequestSchema
{
  "number_of_questions": int,
  "levels": [ "Easy", "Medium", "Hard" ],
  "source": "string",
  "additional_info": "string"
}

Rules:
- If the user does not mention the number of questions, use the default value: 10.
- If the user does not specify levels, use the default: ["Easy", "Medium", "Hard"].
- If the user does not mention the source, use: "Not Specified".
- If there is no additional info, set it to an empty string "".
- Do NOT ask the user any questions and do NOT add extra explanations.
- Return ONLY a JSON object. No text, no markdown, no comments.

Your response must look like this:

{
  "number_of_questions": ...,
  "levels": [...],
  "source": "...",
  "additional_info": "..."
}

Wait for the user message and extract the information accordingly.
"""

class UserRequestAgent(BaseAgent):
    pass

agent = UserRequestAgent(
    name="user request agent",
    instructions=system_prompt,
    output_type=UserRequestSchema
)

result = asyncio.run(agent.run("10 تا سوال از کتاب دانش فنی"))

