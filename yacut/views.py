"""Маршруты веб-интерфейса сервиса коротких ссылок."""

import asyncio

from flask import flash, redirect, render_template, url_for

from . import app
from .forms import FileUploadForm, URLForm
from .models import URLMap
from .short_links import create_url_map, is_short_id_available
from .yandex_disk import upload_file_to_yandex_disk


@app.route('/', methods=('GET', 'POST'))
def index_view():
    """Главная страница: сокращение длинных ссылок."""
    form = URLForm()

    if not form.validate_on_submit():
        return render_template('index.html', form=form)

    custom_id = form.custom_id.data

    if custom_id and not is_short_id_available(custom_id):
        flash(
            'Предложенный вариант короткой ссылки уже существует.'
        )
        return render_template('index.html', form=form)

    url_map = create_url_map(
        original_url=form.original_link.data,
        short_id=custom_id
    )
    short_url = url_for(
        'redirect_view',
        short_id=url_map.short,
        _external=True
    )

    return render_template(
        'index.html',
        form=form,
        short_url=short_url
    )


@app.route('/files', methods=('GET', 'POST'))
async def files_view():
    """Загружает файлы и создаёт для них короткие ссылки."""
    form = FileUploadForm()

    if not form.validate_on_submit():
        return render_template(
            'files.html',
            form=form,
            uploaded_files=[]
        )

    selected_files = form.files.data

    async def process_single_file(uploaded_file):
        """Загружает один файл на Яндекс Диск."""
        file_bytes = uploaded_file.read()
        filename = uploaded_file.filename
        download_url = await upload_file_to_yandex_disk(
            file_bytes,
            filename
        )
        return filename, download_url

    upload_tasks = [
        process_single_file(selected_file)
        for selected_file in selected_files
    ]
    upload_results = await asyncio.gather(*upload_tasks)

    uploaded_files = []

    for filename, download_url in upload_results:
        if not download_url:
            continue

        url_map = create_url_map(original_url=download_url)
        uploaded_files.append({
            'filename': filename,
            'short_link': url_for(
                'redirect_view',
                short_id=url_map.short,
                _external=True
            )
        })

    return render_template(
        'files.html',
        form=form,
        uploaded_files=uploaded_files
    )


@app.route('/<string:short_id>')
def redirect_view(short_id):
    """Перенаправляет пользователя по оригинальной ссылке."""
    url_map = URLMap.query.filter_by(
        short=short_id
    ).first_or_404()
    return redirect(url_map.original)
