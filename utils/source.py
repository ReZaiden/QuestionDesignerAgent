import json

from utils.config import Config
from utils.logger import setup_logger
from pathlib import Path
import glob
import os
import base64
from openai import OpenAI

logger = setup_logger("utils")

class Source:
    CONFIG = Config()

    def __init__(self):
        self.directory = Path(__file__).parent.parent / Source.CONFIG.get()["source"]["directory"]
        self.json_db = Path(__file__).parent.parent / Source.CONFIG.get()["source"]["json_db"]
        self.extension = Source.CONFIG.get()["source"]["extensions"]
        self.paths = []
        self.names = []
        self.sources = {}
        self.vector_store_id = Source.CONFIG.get()["source"]["vector_store_id"]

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

    def uploaded(self, path):
        with open(self.json_db, "r") as f:
            data = json.load(f)
        for source in data:
            if source["path"] == path:
                return True
        return False

    def convert_to_bs64(self, path):
        self.check_exist(path)
        with open(path, 'rb') as f:
            data = f.read()
        base64_string = base64.b64encode(data).decode("utf-8")
        return f"data:application/pdf;base64,{base64_string}"

    def create_vector_store(self, name="Sources"):
        if not self.vector_store_id or not self.vector_store_id.startswith("vs_"):
            client = OpenAI(api_key=Config.AI_API_KEY, base_url=Config.AI_BASE_URL)
            vector_store = client.vector_stores.create(name=name)
            self.vector_store_id = vector_store.id
            data = Source.CONFIG.get()
            data["source"]["vector_store_id"] = self.vector_store_id
            Source.CONFIG.update_yaml(data)
        return self.vector_store_id

    def upload(self, path):
        self.check_exist(path)
        if not self.uploaded(path):
            client = OpenAI(api_key=Config.AI_API_KEY, base_url=Config.AI_BASE_URL)
            with open(path, 'rb') as f:
                file = client.files.create(file=f, purpose="assistants")
            self.create_vector_store()
            vector_store = client.vector_stores.retrieve(self.vector_store_id)
            client.vector_stores.files.create_and_poll(vector_store_id=vector_store.id, file_id=file.id)
            with open(self.json_db, "r") as f:
                data = json.load(f)
            with open(self.json_db, "w") as f:
                data.append({"path": path, "uploaded": True})
                json.dump(data, f)
        return self.vector_store_id
