import pytest
from utils.logger import setup_logger
from agent.user_request_agent import agent
import asyncio

logger = setup_logger("tests")

def test_user_request_agent():
    result = asyncio.run(agent.run("10 question from Math book with hard and easy level"))
    assert result.number_of_questions == 10
    assert result.levels == ["Easy", "Hard"]
    assert result.source == "Math book"
    logger.info("Test user request agent is successfully!")
