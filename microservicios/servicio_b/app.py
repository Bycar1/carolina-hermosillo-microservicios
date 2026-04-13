from flask import Flask, request, jsonify
import mysql.connector
import time
import os

app = Flask(__name__)

db_config = {
    'host':     os.environ.get('DB_HOST'),
    'user':     os.environ.get('DB_USER'),
    'password': os.environ.get('DB_PASSWORD'),
    'database': os.environ.get('DB_NAME'),
}

@app.route('/notificar', methods=['POST'])
def notificar():
    data      = request.get_json()
    usuario   = data.get('usuario')
    actividad = data.get('actividad')

    print(f"[Servicio B] Procesando notificación para {usuario}...")
    time.sleep(5)

    try:
        conn   = mysql.connector.connect(**db_config)
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO notificaciones (usuario, actividad) VALUES (%s, %s)",
            (usuario, actividad)
        )
        conn.commit()
    except Exception as e:
        print(f"[Servicio B] Error en BD: {e}")
    finally:
        if 'conn' in locals() and conn.is_connected():
            cursor.close()
            conn.close()

    print(f"[Servicio B] ✔ Notificación enviada a {usuario}")
    return jsonify({"status": "notificacion_enviada"}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001, threaded=True)