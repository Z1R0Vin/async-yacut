"""Утилитарные функции для работы со ссылками и Яндекс Диском."""

import os
import random
import string
import aiohttp

from .models import URLMap


def get_unique_short_id(length=6):
    """Генерирует уникальный короткий идентификатор для ссылки."""
    characters = string.ascii_letters + string.digits
    while True:
        short_id = ''.join(random.choices(characters, k=length))
        # Проверяем уникальност, если записи с short нет, выходим из цикла
        if not URLMap.query.filter_by(short=short_id).first():
            return short_id


async def upload_file_to_yandex_disk(file_bytes, filename):
    """Загружает файл на Яндекс Диск и возвращает ссылку на скачивание."""
    token = os.getenv('DISK_TOKEN')
    api_host = 'https://cloud-api.yandex.net/v1'
    headers = {'Authorization': f'OAuth {token}'}
    # Префикс app:/ указывает на изолированную папку приложения на Я.DISC
    disk_path = 'app:/' + filename

    async with aiohttp.ClientSession(headers=headers) as session:
        upload_request_url = f'{api_host}/disk/resources/upload'
        async with session.get(
            upload_request_url,
            params={'path': disk_path, 'overwrite': 'true'}
        ) as response:
            response_data = await response.json()
            upload_url = response_data.get('href')

        if not upload_url:
            return None

        async with session.put(upload_url, data=file_bytes) as upload_response:
            upload_response.raise_for_status()

        download_request_url = f'{api_host}/disk/resources/download'
        async with session.get(
            download_request_url,
            params={'path': disk_path}
        ) as response:
            download_data = await response.json()
            return download_data.get('href')
