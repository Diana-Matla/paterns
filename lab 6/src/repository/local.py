import json
from pathlib import Path

import joblib

from src.config import ROOT


class LocalModelRepository:
    def __init__(self, base_path=ROOT / "artifacts"):
        self.base_path = Path(base_path)

    def save(self, version, pipeline, schema, metadata):
        folder = self.base_path / version
        folder.mkdir(parents=True, exist_ok=True)
        joblib.dump(pipeline, folder / "model.joblib")
        self.save_json(version, "feature_schema.json", schema)
        self.save_json(version, "metadata.json", metadata)

    def load(self, version):
        pipeline = joblib.load(self.base_path / version / "model.joblib")
        schema = self.load_json(version, "feature_schema.json")
        metadata = self.load_json(version, "metadata.json")
        return pipeline, schema, metadata

    def save_json(self, version, name, content):
        folder = self.base_path / version
        folder.mkdir(parents=True, exist_ok=True)
        text = json.dumps(content, ensure_ascii=False, indent=2)
        (folder / name).write_text(text, encoding="utf-8")

    def load_json(self, version, name):
        return json.loads((self.base_path / version / name).read_text(encoding="utf-8"))
