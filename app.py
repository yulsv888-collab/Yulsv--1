import os
from dotenv import load_dotenv

from flask import Flask, flash, redirect, render_template, url_for
from flask_bootstrap import Bootstrap5
from flask_sqlalchemy import SQLAlchemy
from flask_login import (
    LoginManager,
    UserMixin,
    current_user,
    login_required,
    login_user,
    logout_user,
)

from forms import ContactoForm, LoginForm, TareaForm

load_dotenv()

app = Flask(__name__)

app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY")
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///proyecto.db"

bootstrap = Bootstrap5(app)
db = SQLAlchemy(app)
login_manager = LoginManager(app)
login_manager.login_view = "login"

class Contacto(UserMixin, db.Model):
    @login_manager.user_loader
    def cargar_usuario(user_id):
        return db.session.get(Contacto, int(user_id))

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    correo = db.Column(db.String(120), nullable=False)

with app.app_context():
    db.create_all()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template(
        "about.html",
        proyecto="Mi primera app Flask"
    )

@app.route("/contacto", methods=["GET", "POST"])
def contacto():
    form = ContactoForm()

    if form.validate_on_submit():

        nuevo_contacto = Contacto(
            nombre=form.nombre.data,
            correo=form.correo.data
        )

        db.session.add(nuevo_contacto)
        db.session.commit()

        flash(
            f"¡Gracias, {form.nombre.data}! Recibimos tus datos.",
            "success"
        )

        return redirect(url_for("contacto"))

    return render_template(
        "contacto.html",
        form=form
    )

@app.route("/contactos")
def contactos():

    lista_contactos = Contacto.query.all()

    return render_template(
        "contactos.html",
        contactos=lista_contactos
    )

@app.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):

    contacto = Contacto.query.get_or_404(id)

    form = ContactoForm()

    if form.validate_on_submit():

        contacto.nombre = form.nombre.data
        contacto.correo = form.correo.data

        db.session.commit()

        flash(
            "Contacto actualizado correctamente",
            "success"
        )

        return redirect(url_for("contactos"))

    form.nombre.data = contacto.nombre
    form.correo.data = contacto.correo

    return render_template(
        "editar_contacto.html",
        form=form
    )

@app.route("/eliminar/<int:id>")
def eliminar(id):

    contacto = Contacto.query.get_or_404(id)

    db.session.delete(contacto)
    db.session.commit()

    flash(
        "Contacto eliminado correctamente",
        "success"
    )

    return redirect(url_for("contactos"))

@app.route("/login", methods=["GET", "POST"])
def login():

    form = LoginForm()

    if form.validate_on_submit():

        usuario = Contacto.query.filter_by(
            correo=form.correo.data
        ).first()

        if usuario:
            login_user(usuario)
            return redirect(url_for("perfil"))

        flash(
            "No encontramos ese correo.",
            "warning"
        )

    return render_template(
        "login.html",
        form=form
    )

@app.route("/perfil")
@login_required
def perfil():
    return render_template("perfil.html")

@app.route("/logout")
def logout():
    logout_user()

    flash(
        "Sesión cerrada",
        "info"
    )

    return redirect(url_for("index"))

# --- 1. FUNCIÓN MODIFICADA ---
@app.route("/tareas/nueva", methods=["GET", "POST"])
def nueva_tarea():
    form = TareaForm()

    if form.validate_on_submit():
        tarea = {
            "id": 1,
            "titulo": form.titulo.data,
            "fecha_limite": form.fecha_limite.data,
            "completada": False,
        }

        flash(
            f"Tarea '{form.titulo.data}' creada correctamente",
            "success"
        )

        return redirect(url_for("tareas"))

    return render_template(
        "nueva_tarea.html",
        form=form
    )

# --- 2. FUNCIÓN MODIFICADA ---
@app.route("/tareas")
def tareas():
    tareas_demo = [
        {
            "id": 1,
            "titulo": "Aprender Flask",
            "fecha_limite": "2026-12-01",
            "completada": False,
        },
        {
            "id": 2,
            "titulo": "Terminar AC3",
            "fecha_limite": "2026-12-05",
            "completada": True,
        },
    ]

    return render_template(
        "tareas.html",
        tareas=tareas_demo
    )

if __name__ == "__main__":
    app.run(debug=True)