import json
import os
from pathlib import Path

from army_builder.domain.serializable import Serializable


class JsonRepo:
    def __init__(self, file_store: str | Path):
        self._file_store = file_store

    def _objects(self) -> list[dict]:
        with open(self._file_store) as f:
            return json.load(f)

    def _save_objects(self, objects: list[Serializable]):
        objects_dicts: list[dict] = [obj.to_dict() for obj in objects]

        tmp_path = Path(self._file_store).with_suffix("json.tmp")
        with open(tmp_path) as f:
            json.dump(objects_dicts, f)
            f.flush()
            os.fsync(f.fileno())

        os.replace(tmp_path, self._file_store)

    def list(self) -> list[Serializable]:
        return [
            Serializable.from_dict(obj) for obj in self._objects()
        ]

    def delete(self, warscroll: Warscroll):
        ws: list[Warscroll] = self.list()
        ws.remove(warscroll)
        self._save_objects(ws)
