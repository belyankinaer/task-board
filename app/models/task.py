from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
import uuid


class Priority(str, Enum):
    LOW = "Низкий"
    MEDIUM = "Средний"
    HIGH = "Высокий"


def _generate_task_id() -> str:
    return f"Task:{uuid.uuid4()}"


def _generate_type_task_id() -> str:
    return f"TypeTask:{uuid.uuid4()}"


def _now() -> datetime:
    return datetime.now()


@dataclass
class Task:
    id: str = field(default_factory=_generate_task_id, description="ID")
    number: str = field(default="", description="Номер")
    number_seq: int = field(default=0, description="Последовательный номер")
    title: str = field(default="", description="Заголовок задачи")
    priority: Priority = field(default=Priority.MEDIUM, description="Приоритет задачи")
    type_id: str = field(default="", description="ID типа задачи")
    status_id: str = field(default="", description="ID статуса задачи")
    author_id: str = field(default="", description="ID автора")
    created_by: str = field(default="", description="Кто создал")
    created_at: datetime = field(default_factory=_now, description="Дата создания")
    updated_by: str = field(default="", description="Кто обновил")
    updated_at: datetime = field(default_factory=_now, description="Дата обновления")


@dataclass
class TypeTask:
    id: str = field(default_factory=_generate_type_task_id, description="ID")
    name: str = field(default="", description="Название")
    prefix: str = field(default="", description="Префикс номера")
    last_number: int = field(default=0, description="Последний номер")
    created_by: str = field(default="", description="Кто создал")
    created_at: datetime = field(default_factory=_now, description="Дата создания")
    updated_by: str = field(default="", description="Кто обновил")
    updated_at: datetime = field(default_factory=_now, description="Дата обновления")
