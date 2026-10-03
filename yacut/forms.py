"""Формы для работы со ссылками и загрузкой файлов."""

from flask_wtf import FlaskForm
from wtforms import (
    MultipleFileField,
    StringField,
    SubmitField,
    URLField
)
from wtforms.validators import (
    DataRequired,
    Length,
    Optional,
    Regexp,
    URL
)

from .constants import MAX_SHORT_ID_LENGTH, SHORT_ID_PATTERN


class URLForm(FlaskForm):
    """Форма для создания короткой ссылки."""

    original_link = URLField(
        'Длинная ссылка',
        validators=[
            DataRequired(message='Обязательное поле'),
            URL(message='Некорректный URL')
        ]
    )
    custom_id = StringField(
        'Ваш вариант короткой ссылки',
        validators=[
            Length(
                max=MAX_SHORT_ID_LENGTH,
                message=(
                    'Указано недопустимое имя для короткой ссылки'
                )
            ),
            Optional(),
            Regexp(
                SHORT_ID_PATTERN,
                message=(
                    'Можно использовать только латинские буквы и цифры'
                )
            )
        ]
    )
    submit = SubmitField('Создать')


class FileUploadForm(FlaskForm):
    """Форма для множественной загрузки файлов."""

    files = MultipleFileField(
        'Выберите файлы',
        validators=[
            DataRequired(message='Необходимо выбрать хотя бы один файл')
        ]
    )
    submit = SubmitField('Загрузить')
