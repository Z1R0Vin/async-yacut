"""Конфигурация приложения Flask.

Содержит настройки подключения к базе данных SQLAlchemy,
параметры безопасности и считывание переменных окружения.
"""

import os


class Config:
    SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URI',
                                        default='sqlite:///db.sqlite3')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = os.getenv('SECRET_KEY',
                           default='SUP3R-S3CR3T-K3Y-F0R-MY-PR0J3CT')
