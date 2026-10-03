"""Создание и проверка коротких ссылок."""
import random
import string

from . import db
from .constants import GENERATED_SHORT_ID_LENGTH, RESERVED_SHORT_IDS
from .models import URLMap

SHORT_ID_CHARACTERS = string.ascii_letters + string.digits


def is_short_id_available(short_id):
    """Проверяет, можно ли использовать короткий идентификатор."""
    return (
        short_id not in RESERVED_SHORT_IDS
        and URLMap.query.filter_by(short=short_id).first() is None
    )


def get_unique_short_id(length=GENERATED_SHORT_ID_LENGTH):
    """Генерирует свободный короткий идентификатор."""
    while True:
        short_id = ''.join(
            random.choices(SHORT_ID_CHARACTERS, k=length)
        )
        if is_short_id_available(short_id):
            return short_id


def create_url_map(original_url, short_id=None):
    """Создаёт и сохраняет короткую ссылку."""
    if not short_id:
        short_id = get_unique_short_id()

    url_map = URLMap(
        original=original_url,
        short=short_id
    )
    db.session.add(url_map)
    db.session.commit()
    return url_map
