from flask import Flask, render_template, request, redirect
import pymysql

app = Flask(__name__)

DB_CONFIG = {
    'host': 'db-actividades.cj6ujny3kotn.us-east-1.rds.amazonaws.com',
    'user': 'admin',
    'password': 'contra123',
    'db': 'proyecto_db'
}
# ----------------------------------------

@app.route('/')
def index():
    conn = pymysql.connect(**DB_CONFIG)
    with conn.cursor() as cursor:
        cursor.execute("SELECT * FROM registros ORDER BY fecha DESC")
        datos = cursor.fetchall()
    conn.close()
    return render_template('index.html', registros=datos)

@app.route('/enviar', methods=['POST'])
def enviar():
    nombre = request.form['nombre']
    msg = request.form['mensaje']
    conn = pymysql.connect(**DB_CONFIG)
    with conn.cursor() as cursor:
        cursor.execute("INSERT INTO registros (nombre_usuario, mensaje) VALUES (%s, %s)", (nombre, msg))
        conn.commit()
    conn.close()
    return redirect('/')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=80)