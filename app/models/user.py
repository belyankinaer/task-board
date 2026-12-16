from dataclasses import dataclass, field
from datetime import datetime
import uuid

from app.models.roles import Roles


def _generate_user_id() -> str:
    return f"User:{uuid.uuid4()}"


def _now() -> datetime:
    return datetime.now()


@dataclass
class User:
    id: str = field(default_factory=_generate_user_id, description="ID")
    name: str = field(default="", description="Имя")
    password: str = field(default="", description="Пароль")
    role: Roles = field(default=Roles.USER, description="Роль")
    created_by: str = field(default="", description="Кто создал")
    created_at: datetime = field(default_factory=_now, description="Дата создания")
    updated_by: str = field(default="", description="Кто обновил")
    updated_at: datetime = field(default_factory=_now, description="Дата обновления")
