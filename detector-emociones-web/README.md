# Detector de Emociones Faciales V3

Aplicación web Flask que detecta emociones faciales en imágenes cargadas desde una URL, usando OpenCV con Haarcascade.

## Tecnologías
- Python + Flask
- OpenCV (headless)
- Gunicorn
- Desplegado en Render.com

## Estructura
```
detector-emociones-web/
├── app.py
├── requirements.txt
├── Procfile
├── haarcascade_frontalface_default.xml
├── templates/
│   └── index.html
└── static/
```

## Uso local
```bash
pip install -r requirements.txt
python app.py
```
Luego abre http://localhost:5000

## Deploy en Render
- Build Command: `pip install -r requirements.txt`
- Start Command: `gunicorn app:app`
