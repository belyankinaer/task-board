from datetime import datetime
from enum import Enum
from uuid import uuid4

from pydantic import BaseModel, Field


class Priority(str, Enum):
    LOW = "Низкий"
    MEDIUM = "Средний"
    HIGH = "Высокий"


def _generate_task_id() -> str:
    return f"Task:{uuid4()}"


def _generate_type_task_id() -> str:
    return f"TypeTask:{uuid4()}"


class Task(BaseModel):
    id: str = Field(default_factory=_generate_task_id, description="ID", examples = ["Task:1"])
    number: str = Field(description="Номер задачи",examples = ["TaskType:1"])
    number_seq: int = Field(default=0, description="Последовательный номер задачи с этим типом",examples = [1] )
    title: str = Field(description="Заголовок задачи")
    priority: Priority = Field(default=Priority.MEDIUM, description="Приоритет задачи")
    type_id: str = Field(description="ID типа задачи")
    status_id: str = Field(description="ID статуса задачи")
    author_id: str = Field(description="ID автора")
    created_by: str = Field(description="Кто создал")
    created_at: datetime = Field(default_factory=datetime.now, description="Дата создания")
    updated_by: str = Field(default="", description="Кто обновил")
    updated_at: datetime = Field(default_factory=datetime.now,description="Дата обновления")


class TypeTask(BaseModel):
    id: str = Field(default_factory=_generate_type_task_id, description="ID")
    name: str = Field(description="Название")
    prefix: str = Field(description="Префикс номера")
    last_number: int = Field(default=0, description="Последний номер созданной задачи с этим типом")
    created_by: str = Field(description="Кто создал")
    created_at: datetime = Field(default_factory=datetime.now, description="Дата создания")
    updated_by: str = Field(default="", description="Кто обновил")
    updated_at: datetime = Field(default_factory=datetime.now, description="Дата обновления")
