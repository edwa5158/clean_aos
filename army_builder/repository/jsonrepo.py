import os
import json
from pathlib import Path

from army_builder.domain.warscroll import Warscroll


class JsonRepo:
    def __init__(self, warscrolls_store: str | Path):
        self._warscrolls_store = warscrolls_store

    def _warscrolls(self) -> list[dict]:
        with open(self._warscrolls_store) as f:
            return json.load(f)

    def _save_warscrolls(self, warscrolls: list[Warscroll]):
        warscrolls_dicts: list[dict] = [ws.to_dict() for ws in warscrolls]

        tmp_path = Path(self._warscrolls_store).with_suffix("json.tmp")              
        with open(tmp_path) as f:
            json.dump(warscrolls_dicts, f)
            f.flush()
            os.fsync(f.fileno())

        os.replace(tmp_path, self._warscrolls_store)

    def list(self) -> list[Warscroll]:
        return [
            Warscroll.from_dict(warscroll_dict) for warscroll_dict in self._warscrolls()
        ]

    def delete(self, warscroll: Warscroll):
        ws: list[Warscroll] = self.list()
        ws.remove(warscroll)
        self._save_warscrolls(ws)
