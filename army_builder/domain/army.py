import uuid
from dataclasses import dataclass, field

from army_builder.domain.regiment import Regiment
from army_builder.domain.serializable import Serializable


@dataclass
class Army(Serializable):
    id: uuid.UUID
    name: str
    regiment: list[Regiment] = field(default_factory=list)
