
from flask import Flask
import mysql.connector
import os

app = Flask(__name__)

# Identificar el entorno de ejecucion
APP_ENV = os.getenv("APP_ENV", "development").lower()


@app.route("/health")
def health():
    return "OK", 200


@app.route("/")
def hola_mundo():

    # PRODUCCION: funcionamiento sin base de datos
    if APP_ENV == "production":
        return """
        <!DOCTYPE html>
        <html lang="es">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Hola Mundo desde Docker</title>
        </head>
        <body>
            <h1>¡Hola Mundo desde Docker!</h1>
            <p>Aplicación desarrollada con Python y Flask.</p>
            <p>Entorno: Producción.</p>
            <p>Desplegada automáticamente mediante GitHub Actions y Render.</p>
        </body>
        </html>
        """

    # DESARROLLO LOCAL: conexion con MySQL
    conexion = None
    cursor = None

    try:
        conexion = mysql.connector.connect(
            host=os.getenv("DB_HOST", "db"),
            user=os.getenv("DB_USER", "appuser"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME", "holamundo")
        )

        cursor = conexion.cursor()
        cursor.execute("SELECT DATABASE()")
        base_datos = cursor.fetchone()[0]

        return f"""
        <!DOCTYPE html>
        <html lang="es">
        <head>
            <meta charset="UTF-8">
            <title>Hola Mundo desde Docker</title>
        </head>
        <body>
            <h1>¡Hola Mundo desde Docker!</h1>
            <p>Aplicación desarrollada con Python y Flask.</p>
            <p>Conexión exitosa a MySQL.</p>
            <p>Base de datos: {base_datos}</p>
        </body>
        </html>
        """

    except mysql.connector.Error:
        app.logger.exception("Error de conexión con MySQL")
        return "No se pudo conectar con la base de datos.", 503

    finally:
        if cursor is not None:
            cursor.close()

        if conexion is not None and conexion.is_connected():
            conexion.close()


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
