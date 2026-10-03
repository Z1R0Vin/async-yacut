"""Модель для хранения и сериализации ссылок."""

from datetime import datetime

from . import db
from .constants import MAX_SHORT_ID_LENGTH


class URLMap(db.Model):
    """Модель для хранения связок оригинального и сокращенного URL."""

    id = db.Column(db.Integer, primary_key=True)
    original = db.Column(db.Text, nullable=False)
    short = db.Column(db.String(MAX_SHORT_ID_LENGTH),
                      unique=True, nullable=False)
    timestamp = db.Column(db.DateTime, index=True, default=datetime.now)

    def to_dict(self):
        """Преобразует экземпляр модели в словарь."""
        return dict(
            url=self.original,
            short_link=self.short
        )