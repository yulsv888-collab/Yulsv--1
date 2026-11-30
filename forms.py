from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, DateField
from wtforms.validators import DataRequired, Email, Optional


class ContactoForm(FlaskForm):

    nombre = StringField(
        "Nombre",
        validators=[
            DataRequired(message="Escribe tu nombre"),
        ],
    )

    correo = StringField(
        "Correo",
        validators=[
            DataRequired(message="Escribe tu correo"),
            Email(
                message="Escribe un correo válido, por ejemplo ana@correo.com"
            ),
        ],
    )

    enviar = SubmitField("Enviar")


class LoginForm(FlaskForm):

    correo = StringField(
        "Correo",
        validators=[
            DataRequired(message="Escribe tu correo"),
            Email(
                message="Escribe un correo válido"
            ),
        ],
    )

    entrar = SubmitField("Entrar")


class TareaForm(FlaskForm):

    titulo = StringField(
        "Título",
        validators=[
            DataRequired(
                message="Escribe el título de la tarea"
            ),
        ],
    )

    fecha_limite = DateField(
        "Fecha límite (opcional)",
        validators=[
            Optional(),
        ],
    )

    enviar = SubmitField("Guardar")