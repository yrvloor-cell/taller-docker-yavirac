# Aplicación web Python con Flask

Aplicación web sencilla creada con Flask, con pruebas unitarias Pytest y publicación automatizada en GitHub Container Registry (GHCR).

## Ejecutar localmente (Windows)

Desde esta carpeta:

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
pytest -v
python app.py
```

Abrir:
- http://localhost:5000
- http://localhost:5000/saludo

## Construir y ejecutar con Docker

Desde la raíz del repositorio:

```powershell
docker build -t aplicacion-python -f python-app/Dockerfile python-app
docker run --rm -p 5000:5000 aplicacion-python
```

## Descargar la imagen publicada en GHCR

```powershell
docker pull ghcr.io/yrvloor-cell/taller-docker-yavirac-python:latest
docker run --rm -p 5000:5000 ghcr.io/yrvloor-cell/taller-docker-yavirac-python:latest
```

Después abrir http://localhost:5000.

## Automatización

El workflow ubicado en `.github/workflows/python-ghcr.yml` ejecuta Pytest en cada push y pull request a `main`. En los push a `main`, si las pruebas pasan, construye y publica la imagen en GHCR y comprueba que pueda descargarse.

La primera publicación puede requerir cambiar manualmente la visibilidad del paquete a **Public** desde GitHub: perfil > Packages > paquete > Package settings > Change visibility > Public.
