from app import app


def test_inicio():
    cliente = app.test_client()

    respuesta = cliente.get("/")

    assert respuesta.status_code == 200


def test_tareas():
    cliente = app.test_client()

    respuesta = cliente.get("/tareas")

    assert respuesta.status_code == 200


def test_login():
    cliente = app.test_client()

    respuesta = cliente.get("/login")

    assert respuesta.status_code == 200