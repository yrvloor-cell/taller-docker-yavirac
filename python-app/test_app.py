from app import app


def test_inicio():
    cliente = app.test_client()
    respuesta = cliente.get("/")

    assert respuesta.status_code == 200
    assert "Mi aplicación Python funciona correctamente" in respuesta.get_data(as_text=True)


def test_saludo():
    cliente = app.test_client()
    respuesta = cliente.get("/saludo")

    assert respuesta.status_code == 200
    datos = respuesta.get_json()

    assert datos["estado"] == "correcto"
    assert datos["mensaje"] == "Bienvenido a mi aplicación web"
