from flask import Flask, render_template, request
import cv2
import requests
import os
import time
import numpy as np

app = Flask(__name__)

# Cargamos el clasificador de rostros al iniciar el servidor
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

face_cascade = cv2.CascadeClassifier(
    os.path.join(BASE_DIR, "haarcascade_frontalface_default.xml")
)

STATIC_DIR = "static"
if not os.path.exists(STATIC_DIR):
    os.makedirs(STATIC_DIR)


@app.route("/")
def index():
    return render_template("index.html", emocion=None, imagen=None, error=None)


@app.route("/analizar", methods=["POST"])
def analizar():
    url = request.form.get("url")

    if not url:
        return render_template("index.html", emocion=None, imagen=None, error="Debes ingresar una URL.")

    try:
        # Descargar imagen desde la URL
        respuesta = requests.get(url, timeout=10)
        img_array = np.frombuffer(respuesta.content, np.uint8)
        imagen = cv2.imdecode(img_array, cv2.IMREAD_COLOR)

        if imagen is None:
            raise ValueError("No se pudo leer la imagen desde esa URL.")

        gris = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)

        rostros = face_cascade.detectMultiScale(
            gris,
            scaleFactor=1.3,
            minNeighbors=5
        )

        if len(rostros) == 0:
            return render_template(
              "index.html",
             emocion=emocion_final,
             imagen=f"/static/resultado.jpg?t={int(time.time())}",
             error=None
            
)

        emocion_final = ""

        for (x, y, w, h) in rostros:
            rostro = gris[y:y+h, x:x+w]
            brillo = rostro.mean()

            if brillo > 170:
                emocion_final = "Sorprendido"
            elif brillo > 130:
                emocion_final = "Feliz"
            elif brillo > 90:
                emocion_final = "Triste"
            else:
                emocion_final = "Enojado"

            cv2.rectangle(imagen, (x, y), (x+w, y+h), (0, 255, 0), 2)
            cv2.putText(
                imagen,
                emocion_final,
                (x, y - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
            )

        # Guardar resultado en static/ para que Flask lo sirva al navegador
        salida = os.path.join(STATIC_DIR, "resultado.jpg")
        cv2.imwrite(salida, imagen)

        return render_template(
            "index.html",
            emocion=emocion_final,
            imagen="/static/resultado.jpg",
            error=None
        )

    except Exception as e:
        return render_template(
            "index.html",
            emocion=None,
            imagen=None,
            error=f"Error: {str(e)}"
        )


if __name__ == "__main__":
    app.run(debug=True)
