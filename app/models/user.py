from datetime import datetime
from uuid import uuid4

from pydantic import BaseModel, Field

from app.models.roles import Roles


def _generate_user_id() -> str:
    return f"User:{uuid4()}"


class User(BaseModel):
    id: str = Field(default_factory=_generate_user_id, description="id пользователя")
    name: str = Field(description="Имя пользователя")
    password: str = Field(description="Пароль пользователя")
    role: Roles = Field(default=Roles.USER, description="Роль пользователя")
    created_by: str = Field(description="Кто создал")
    created_at: datetime = Field(default_factory=datetime.now, description="Дата создания")
    updated_by: str = Field(description="Кто обновил")
    updated_at: datetime = Field(default_factory=datetime.now, description="Дата обновления")
