import os
import uuid
from datetime import datetime

from app.constants import ALLOWED_ENTITY_TYPES, DB_DIR


class BaseCrud:
    def __init__(self, entity_type: str, entity_data):
        self.__validate_entity_type(entity_type)
        self.__entity_type = entity_type
        self.__entity_data = entity_data

        self.__entity_dir = self.__get_or_create_entity_db_dir()

    def __validate_entity_type(self, entity_type: str):
        if entity_type not in ALLOWED_ENTITY_TYPES:
            raise ValueError('Неверный тип сущности')

    def __get_or_create_entity_db_dir(self):
        entity_dir = f"{DB_DIR}/{self.__entity_type}"

        if not os.path.exists(entity_dir):
            os.makedirs(entity_dir)

        return entity_dir

    def create_entity(self):
        entity_id = self.__generate_entity_id()

        record_data = dict(
            id=entity_id,
            **self.__entity_data
              ** self.__get_system_fields(),
        )

        # todo запись в файл

    def __get_system_fields(self) -> dict:
        current_datetime = datetime.now()
        author_id = self.__get_author

        system_fields = dict(
            created_at=current_datetime,
            updated_at=current_datetime,
            created_by=author_id,
            updated_by=author_id
        )

        return system_fields

    def __generate_entity_id(self) -> str:
        entity_id = f"{self.entity_type}:{uuid.uuid4()}"
        return entity_id

    def __get_author(self) -> str:
        if self.__entity_data.get('author'):
            return self.__entity_data['author']
