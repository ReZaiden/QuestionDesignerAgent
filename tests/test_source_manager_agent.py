import pytest
from utils.logger import setup_logger
from agent.source_manager_agent import agent
import asyncio

logger = setup_logger("tests")

def test_user_request_agent():
    result = asyncio.run(agent.run("دانش فنی تخصصی"))[0]
    assert result.name == "دانش فنی تخصصی.pdf"
    assert result.path == "D:\\programming\\projects\\python\\web\\QuestionDesignerAgent\\project\\sources\\دانش فنی تخصصی.pdf"
    logger.info("Test source manager agent is successfully!")
