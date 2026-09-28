# YaCut — сервис укорачивания ссылок и загрузки файлов

YaCut — это веб-сервис для сокращения длинных URL-адресов с возможностью выбора пользовательского идентификатора. Дополнительно реализована функция пакетной асинхронной загрузки файлов на Яндекс Диск с автоматической генерацией коротких ссылок для их скачивания.

## Ключевые возможности

* **Сокращение ссылок**: генерация уникального 6-символьного идентификатора или использование собственного варианта (до 16 символов).
* **Асинхронная загрузка файлов**: параллельная загрузка нескольких файлов на Яндекс Диск через `aiohttp` и API Яндекс Диска с выдачей коротких ссылок на скачивание.
* **REST API**: программный интерфейс для создания коротких ссылок и получения оригинальных URL.
* **Валидация данных**: защита от дублирования ссылок, занятых системных адресов (например, `/files`) и некорректных символов.

## Стек технологий

* **Язык**: Python 3.7+
* **Фреймворк**: Flask
* **База данных и ORM**: SQLite, Flask-SQLAlchemy
* **Формы и валидация**: Flask-WTF, WTForms
* **Асинхронные запросы**: aiohttp, asyncio
* **Тестирование**: pytest

## Установка и запуск проекта

### 1. Клонирование репозитория

```bash
git clone [https://github.com/Z1R0Vin/async-yacut.git](https://github.com/Z1R0Vin/async-yacut.git)
cd async-yacut
```


2. Настройка виртуального окружения

Создайте и активируйте виртуальное окружение:

⚬ Для macOS/Linux:
  python3 -m venv venv
  source venv/bin/activate
  
⚬ Для Windows:
  python -m venv venv
  venv\Scripts\activate
  

Установите необходимые зависимости:

pip install --upgrade pip
pip install -r requirements.txt


3. Переменные окружения

Создайте файл .env в корневой папке проекта и задайте переменные:

FLASK_APP=yacut
FLASK_ENV=development
FLASK_DEBUG=1
SECRET_KEY=your_secret_key_here
DATABASE_URI=sqlite:///db.sqlite3
DISK_TOKEN=ваш_oauth_токен_яндекс_диска


4. Инициализация базы данных

Инициализируйте таблицы базы данных через Flask Shell:

flask shell


В открывшейся консоли выполните:

from yacut import db
db.create_all()
exit()


5. Запуск сервера разработки

flask run


Проект станет доступен по адресу: http://127.0.0.1:5000

Примеры работы с API

Создание короткой ссылки

⚬ Эндпоинт: POST /api/id/
⚬ Заголовки: Content-Type: application/json

Пример тела запроса с кастомным ID:

{
  "url": "[https://practicum.yandex.ru/](https://practicum.yandex.ru/)",
  "custom_id": "ypracticum"
}


Пример успешного ответа (201 Created):

{
  "url": "[https://practicum.yandex.ru/](https://practicum.yandex.ru/)",
  "short_link": "[http://127.0.0.1:5000/ypracticum](http://127.0.0.1:5000/ypracticum)"
}


Получение оригинальной ссылки

⚬ Эндпоинт: GET /api/id/{short_id}/

Пример успешного ответа (200 OK):

{
  "url": "[https://practicum.yandex.ru/](https://practicum.yandex.ru/)"
}


Тестирование

Для запуска тестов используйте команду:

pytest


Автор

Лисицын Илья (@Z1R0Vin)
