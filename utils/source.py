from utils.config import Config
from utils.logger import setup_logger
from pathlib import Path
import glob
import os
import base64
from openai import OpenAI

logger = setup_logger("utils")

class Source:
    CONFIG = Config().get()

    def __init__(self):
        self.directory = Path(__file__).parent.parent / Source.CONFIG["source"]["directory"]
        self.extension = Source.CONFIG["source"]["extensions"]
        self.paths = []
        self.names = []
        self.sources = {}

    def load(self):
        self.paths = []
        self.names = []
        for ext in self.extension:
            self.paths += glob.glob(f"{self.directory}/*{ext}")
        for path in self.paths:
            self.names.append(os.path.basename(path))
        self.sources = dict(zip(self.names, self.paths))
        self.sources = [{"name": name, "path": path} for name, path in zip(self.names, self.paths)]
        return self.sources

    def check_exist(self, path):
        if path not in self.paths:
            logger.error(f"File not found or not loaded: {path}")
            raise FileNotFoundError(f"File not found or not loaded: {path}")
        return True

    def convert_to_bs64(self, path):
        self.check_exist(path)
        with open(path, 'rb') as f:
            data = f.read()
        base64_string = base64.b64encode(data).decode("utf-8")
        return f"data:application/pdf;base64,{base64_string}"

    def upload(self, path):
        self.check_exist(path)
        client = OpenAI(api_key=Config.AI_API_KEY, base_url=Config.AI_BASE_URL)
        with open(path, 'rb') as f:
            file = client.files.create(file=f, purpose="user_data")
        return file
