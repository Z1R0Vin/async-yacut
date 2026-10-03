"""REST API для создания и получения коротких ссылок."""

import re
from http import HTTPStatus

from flask import jsonify, request, url_for

from . import app
from .constants import MAX_SHORT_ID_LENGTH, SHORT_ID_PATTERN
from .error_handlers import InvalidAPIUsage
from .models import URLMap
from .short_links import create_url_map, is_short_id_available


@app.route('/api/id/', methods=('POST',))
def add_short_link():
    """Создаёт короткую ссылку на основе переданного JSON."""
    request_data = request.get_json(silent=True)

    if not request_data:
        raise InvalidAPIUsage('Отсутствует тело запроса')

    if 'url' not in request_data:
        raise InvalidAPIUsage(
            '"url" является обязательным полем!'
        )

    custom_id = request_data.get('custom_id')

    if custom_id and (
        not isinstance(custom_id, str)
        or len(custom_id) > MAX_SHORT_ID_LENGTH
        or re.fullmatch(SHORT_ID_PATTERN, custom_id) is None
    ):
        raise InvalidAPIUsage(
            'Указано недопустимое имя для короткой ссылки'
        )

    if custom_id and not is_short_id_available(custom_id):
        raise InvalidAPIUsage(
            'Предложенный вариант короткой ссылки уже существует.'
        )

    url_map = create_url_map(
        original_url=request_data['url'],
        short_id=custom_id
    )

    return jsonify({
        'url': url_map.original,
        'short_link': url_for(
            'redirect_view',
            short_id=url_map.short,
            _external=True
        )
    }), HTTPStatus.CREATED


@app.route('/api/id/<string:short_id>/', methods=('GET',))
def get_original_url(short_id):
    """Возвращает оригинальный URL по короткому идентификатору."""
    url_map = URLMap.query.filter_by(short=short_id).first()

    if url_map is None:
        raise InvalidAPIUsage(
            'Указанный id не найден',
            HTTPStatus.NOT_FOUND
        )

    return jsonify({'url': url_map.original})
