from __future__ import annotations

import dataclasses
from dataclasses import dataclass


@dataclass
class Serializable:
    @classmethod
    def from_dict(cls, d: dict) -> Serializable:
        return cls(**d)

    def to_dict(self) -> dict:
        return dataclasses.asdict(self)
