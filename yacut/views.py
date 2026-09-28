"""Маршруты и контроллеры веб-интерфейса сервиса сопоставления ссылок."""

import asyncio
from flask import (
    flash, redirect,
    render_template,
    request, url_for
)

from . import app, db
from .forms import FileUploadForm, URLForm
from .models import URLMap
from .utils import get_unique_short_id, upload_file_to_yandex_disk


@app.route('/', methods=['GET', 'POST'])
def index_view():
    """Главная страница: сокращение длинных веб-ссылок."""
    form = URLForm()
    if form.validate_on_submit():
        custom_id = form.custom_id.data

        if custom_id:
            # Проверяем, не занят ли ID
            if URLMap.query.filter_by(short=custom_id).first() or (
               custom_id == 'files'):
                flash('Предложенный вариант короткой ссылки уже существует.')
                return render_template('index.html', form=form)
        # Генерация 6-значного случайного идентификатора
        else:
            custom_id = get_unique_short_id()

        url_map = URLMap(
            original=form.original_link.data,
            short=custom_id
        )
        db.session.add(url_map)
        db.session.commit()

        short_url = url_for('redirect_view',
                            short_id=custom_id, _external=True)
        return render_template('index.html', form=form, short_url=short_url)
    return render_template('index.html', form=form)


@app.route('/files', methods=['GET', 'POST'])
async def files_view():
    """Страница загрузки файлов на Яндекс Диск и получения коротких ссылок."""
    form = FileUploadForm()
    uploaded_files = []

    if form.validate_on_submit():
        files = request.files.getlist('files')

        async def process_single_file(file_obj):
            """Выгружает один файл на Диск и генерирует для него slug."""
            file_bytes = file_obj.read()
            filename = file_obj.filename
            download_url = await upload_file_to_yandex_disk(
                file_bytes, filename
            )

            if download_url:
                short_id = get_unique_short_id()
                return filename, download_url, short_id
            return filename, None, None

        tasks = [process_single_file(f) for f in files]
        results = await asyncio.gather(*tasks)

        # Сохраняем успешные загрузки в БД
        for filename, download_url, short_id in results:
            if download_url:
                url_map = URLMap(original=download_url, short=short_id)
                db.session.add(url_map)
                db.session.commit()
                uploaded_files.append({
                    'filename': filename,
                    'short_link': url_for('redirect_view', short_id=short_id,
                                          _external=True)
                })

    return render_template('files.html', form=form,
                           uploaded_files=uploaded_files)


@app.route('/<string:short_id>')
def redirect_view(short_id):
    """Переадресация по короткой ссылке."""
    url_map = URLMap.query.filter_by(short=short_id).first_or_404()
    return redirect(url_map.original)
