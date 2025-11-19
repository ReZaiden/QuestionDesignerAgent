import pytest
from utils.config import Config
from utils.logger import setup_logger

logger = setup_logger("tests")

def test_env_vars():
    assert Config.AI_API_KEY is not None
    assert Config.AI_BASE_URL is not None
    assert Config.AI_MODEL is not None
    logger.info('Test .env variables is successfully!')