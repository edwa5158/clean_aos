from __future__ import annotations

import dataclasses
import uuid
from dataclasses import dataclass
from typing import cast

from army_builder.domain.serializable import Serializable


@dataclass
class Warscroll(Serializable):
    code: uuid.UUID
    name: str
    is_hero: bool = False

    @classmethod
    def from_dict(cls, d: dict) -> Warscroll:
        ws = super().from_dict(d)
        return cast(Warscroll, ws)

    def to_dict(self) -> dict:
        return dataclasses.asdict(self)
