from datetime import datetime
from uuid import uuid4

from pydantic import BaseModel, Field


def _generate_status_id() -> str:
    return f"Status:{uuid4()}"


class Status(BaseModel):
    id: str = Field(default_factory=_generate_status_id, description="ID")
    name: str = Field(description="Название")
    created_by: str = Field(description="Кто создал")
    created_at: datetime = Field(default_factory=datetime.now, description="Дата создания")
    updated_by: str = Field(default="", description="Кто обновил")
    updated_at: datetime = Field(default_factory=datetime.now, description="Дата обновления")
