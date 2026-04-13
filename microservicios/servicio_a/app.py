from flask import Flask, request, jsonify
import mysql.connector
import requests
import os

app = Flask(__name__)

db_config = {
    'host':     os.environ.get('DB_HOST'),
    'user':     os.environ.get('DB_USER'),
    'password': os.environ.get('DB_PASSWORD'),
    'database': os.environ.get('DB_NAME'),
}

NOTIF_URL = os.environ.get('NOTIF_URL', 'http://servicio_b:5001/notificar')

HTML_FORM = """
<!DOCTYPE html><html><body>
<h2>Registro de Actividad de Salud</h2>
<form method="POST" action="/registrar">
  Usuario: <input name="usuario"><br><br>
  Actividad: <input name="actividad"><br><br>
  <input type="submit" value="Registrar">
</form>
</body></html>
"""

@app.route('/')
def index():
    return HTML_FORM

@app.route('/registrar', methods=['POST'])
def registrar():
    data = request.get_json(silent=True) or request.form
    usuario  = data.get('usuario')
    actividad = data.get('actividad')

    if not usuario or not actividad:
        return jsonify({"error": "Faltan datos"}), 400

    try:
        conn   = mysql.connector.connect(**db_config)
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO metas (usuario, actividad) VALUES (%s, %s)",
            (usuario, actividad)
        )
        conn.commit()
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if 'conn' in locals() and conn.is_connected():
            cursor.close()
            conn.close()

    notif_status = ""
    try:
        requests.post(
            NOTIF_URL,
            json={"usuario": usuario, "actividad": actividad},
            timeout=8
        )
        notif_status = "Notificación enviada al Servicio B."
    except requests.exceptions.RequestException:
        notif_status = "⚠️ Servicio de notificaciones en mantenimiento. Tu registro fue guardado."

    return jsonify({
        "mensaje": "Actividad registrada exitosamente.",
        "notificacion": notif_status,
        "usuario": usuario,
        "actividad": actividad
    }), 201

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, threaded=True)