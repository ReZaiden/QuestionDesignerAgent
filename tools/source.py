from agents import function_tool
from utils.source import Source
from typing import List, Dict

sources = Source()
sources.load()

@function_tool
def get_all_sources() -> List[Dict[str, str]]:
    """
    return all sources that available to use
    in list of dictionaries
    schema:
    [
        {
            "name": "name",
            "path": "path",
        }
    ]
    """
    return sources.sources
