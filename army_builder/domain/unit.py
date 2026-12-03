from __future__ import annotations

import dataclasses
import uuid
from dataclasses import dataclass

from army_builder.domain.serializable import Serializable
from army_builder.domain.warscroll import Warscroll


@dataclass
class Unit(Serializable):
    code: uuid.UUID
    warscroll: Warscroll

    @classmethod
    def from_dict(cls, d) -> Unit:
        return cls(**d)

    def to_dict(self) -> dict:
        return dataclasses.asdict(self)
