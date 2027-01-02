import json
import os
from pathlib import Path


class KeyValueStore:
    def __init__(self, file_path="data/store.json"):
        self.file_path = Path(file_path)
        self.data = {}
        self._load()

    def _load(self):
        if self.file_path.exists():
            with open(self.file_path, "r") as file:
                self.data = json.load(file)

    def _save(self):
        self.file_path.parent.mkdir(parents=True, exist_ok=True)

        # Write to a temp file in the same directory, flush it to disk,
        # then rename over the old file. A crash mid-save leaves either
        # the old complete file or the new complete file, never a
        # half-written JSON that fails to load on restart.
        tmp_path = self.file_path.with_suffix(self.file_path.suffix + ".tmp")
        with open(tmp_path, "w") as file:
            json.dump(self.data, file, indent=4)
            file.flush()
            os.fsync(file.fileno())
        os.replace(tmp_path, self.file_path)

    def put(self, key, value):
        self.data[key] = value
        self._save()

    def get(self, key):
        return self.data.get(key)

    def delete(self, key):
        value = self.data.pop(key, None)
        self._save()
        return value
