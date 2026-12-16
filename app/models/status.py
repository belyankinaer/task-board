from dataclasses import dataclass, field
from datetime import datetime
import uuid


def _generate_status_id() -> str:
    return f"Status:{uuid.uuid4()}"


def _now() -> datetime:
    return datetime.now()


@dataclass
class Status:
    id: str = field(default_factory=_generate_status_id, description="ID")
    name: str = field(default="", description="Название")
    created_by: str = field(default="", description="Кто создал")
    created_at: datetime = field(default_factory=_now, description="Дата создания")
    updated_by: str = field(default="", description="Кто обновил")
    updated_at: datetime = field(default_factory=_now, description="Дата обновления")
