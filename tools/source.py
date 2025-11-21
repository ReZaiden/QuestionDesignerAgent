from agents import function_tool, FileSearchTool

from utils.config import Config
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

def file_search() -> FileSearchTool:
    return FileSearchTool(
        max_num_results=3,
        vector_store_ids=[Config.get()["source"]["vector_store_id"]],
        include_search_results=True
    )
