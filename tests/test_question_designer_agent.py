import pytest
from utils.logger import setup_logger
from agent.question_designer_agent import agent
import asyncio

logger = setup_logger("tests")

def test_user_request_agent():
    questions = asyncio.run(agent.run(str({
        "number_of_questions": 5,
        "leve": ["Easy"],
        "source": "MDR",
        "additional_info": ""
    })))
    assert len(questions) == 5
    logger.info("Test question designer agent is successfully!")
