from datetime import datetime
from uuid import uuid4

from pydantic import BaseModel, Field


def _generate_history_task_id() -> str:
    return f"HistoryTask:{uuid4()}"


class Event(BaseModel):
    event_id: int = Field(description="id события", examples = [1])
    number_seq: int = Field(default=0, description="Последовательный номер события",examples = [1] )
    created_at: datetime = Field(default_factory=datetime.now, description="Время события")
    user_id: str = Field(description="Кто создал")
    user_role: str = Field(description="Роль пользователя")
    action: str = Field(description="Тип действия", examples = ["create_task"])
    field: str = Field(default="", description="Какое поле было изменено", examples = ["status_id"])
    old_value: str = Field(default="", description="Старое значение")
    new_value: str = Field(default="", description="Новое значение")


class HistoryTask(BaseModel):
    id: str = Field(default_factory=_generate_history_task_id, description="ID")
    task_id: str = Field(description="ID задачи", examples = ["Task:1"])
    task_number: str = Field(description="Номер задачи", examples = ["TaskType:1"])
    events: list[Event] = Field(default_factory=list, description="Список произошедших событий")
