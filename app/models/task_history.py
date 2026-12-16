from dataclasses import dataclass, field
from datetime import datetime
import uuid


def _generate_history_task_id() -> str:
    return f"HistoryTask:{uuid.uuid4()}"


def _now() -> datetime:
    return datetime.now()


@dataclass
class Event:
    event_id: int = field(default=0, description="ID")
    timestamp: datetime = field(default_factory=_now, description="Время")
    user_id: str = field(default="", description="ID пользователя")
    user_role: str = field(default="", description="Роль пользователя")
    action: str = field(default="", description="Действие")
    field: str = field(default="", description="Поле")
    old_value: str = field(default="", description="Старое значение")
    new_value: str = field(default="", description="Новое значение")


@dataclass
class HistoryTask:
    id: str = field(default_factory=_generate_history_task_id, description="ID")
    task_id: str = field(default="", description="ID задачи")
    task_number: str = field(default="", description="Номер задачи")
    events: list[Event] = field(default_factory=list, description="События")
