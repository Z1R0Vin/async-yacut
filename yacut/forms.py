"""Формы для работы со ссылками и загрузкой файлов."""

from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, URLField, MultipleFileField
from wtforms.validators import DataRequired, Length, URL, Optional, Regexp


class URLForm(FlaskForm):
    """Форма для создания короткой ссылки."""

    original_link = URLField(
        'Длинна ссылки',
        validators=[
            DataRequired(message='Обязательное поле'),
            URL(message='Некоректный URL')
        ]
    )
    custom_id = StringField(
        'Ваш вариант короткой ссылки',
        validators=[
            Length(max=16,
                   message='Указано недопустимое имя для короткой ссылки'),
            Optional(),
            Regexp(
                r'^[A-Za-z0-9]+$',
                message='Можно использовать только латинские буквы и цифры'
            )
        ]
    )
    submit = SubmitField('Создать')


class FileUploadForm(FlaskForm):
    """Форма для множественной загрузки файлов."""

    files = MultipleFileField(
        'Выбирите файлы',
        validators=[
            DataRequired(message='Необходимо выбрать хотя бы один файл')
        ]
    )
    submit = SubmitField('Загрузить')