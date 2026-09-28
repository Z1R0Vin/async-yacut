"""REST API эндпоинты для создания и получения коротких ссылок."""

import re
from http import HTTPStatus
from flask import jsonify, request

from . import app, db
from .error_handlers import InvalidAPIUsage
from .models import URLMap
from .utils import get_unique_short_id


@app.route('/api/id/', methods=['POST'])
def add_short_link():
    """Создает короткую ссылку на основе переданного JSON."""
    data = request.get_json(silent=True)
    if not data:
        raise InvalidAPIUsage('Отсутствует тело запроса')

    if 'url' not in data:
        raise InvalidAPIUsage('"url" является обязательным полем!')

    custom_id = data.get('custom_id')

    if custom_id:
        if len(custom_id) > 16 or not re.match(r'^[A-Za-z0-9]+$', custom_id):
            raise InvalidAPIUsage(
                'Указано недопустимое имя для короткой ссылки')

        if URLMap.query.filter_by(
                short=custom_id).first() or custom_id == 'files':
            raise InvalidAPIUsage(
                'Предложенный вариант короткой ссылки уже существует.')
    else:
        custom_id = get_unique_short_id()

    url_map = URLMap(
        original=data['url'],
        short=custom_id
    )
    db.session.add(url_map)
    db.session.commit()
    return jsonify({
        'url': url_map.original,
        'short_link': f'{request.host_url}{url_map.short}'
    }), HTTPStatus.CREATED


@app.route('/api/id/<string:short_id>/', methods=['GET'])
def get_original_url(short_id):
    """Возвращает оригинальный URL по короткому идентификатору."""
    url_map = URLMap.query.filter_by(short=short_id).first()
    if url_map is None:
        raise InvalidAPIUsage('Указанный id не найден', HTTPStatus.NOT_FOUND)
    return jsonify({'url': url_map.original}), HTTPStatus.OK
