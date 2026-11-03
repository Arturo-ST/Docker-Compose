
from flask import Flask
import mysql.connector
import os

app = Flask(__name__)

@app.route("/")
def hola_mundo():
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

        cursor.close()
        conexion.close()

        return f"""
        <h1>¡Hola Mundo desde Docker!</h1>
        <p>Aplicación desarrollada con Python y Flask.</p>
        <p>Conexión exitosa a MySQL.</p>
        <p>Base de datos: {base_datos}</p>
        """

    except mysql.connector.Error as error:
        return f"Error al conectar con MySQL: {error}", 503


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
