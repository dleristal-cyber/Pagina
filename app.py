from flask import Flask, render_template, request, jsonify, flash
import mysql.connector
from config import DB_CONFIG

app = Flask(__name__)

# clave para mensajes
app.secret_key = "clave_secreta"

# conexión a base de datos
def get_connection():
    return mysql.connector.connect(**DB_CONFIG)


# -----------------------------
# PAGINA PRINCIPAL
# -----------------------------
@app.route('/')
def index():
    return render_template('index.html')


# -----------------------------
# REGISTRO PACIENTE
# -----------------------------
@app.route('/paciente', methods=['GET','POST'])
def paciente():

    if request.method == 'POST':

        nombre = request.form['nombre']
        ap = request.form['ap']
        am = request.form['am']
        edad = request.form['edad']
        correo = request.form['correo']
        telefono = request.form['telefono']

        conn = get_connection()
        cursor = conn.cursor()

        sql = """
        INSERT INTO paciente
        (nombre, ap, am, edad, correo, telefono)
        VALUES (%s,%s,%s,%s,%s,%s)
        """

        values = (nombre, ap, am, edad, correo, telefono)

        cursor.execute(sql, values)
        conn.commit()

        cursor.close()
        conn.close()

        flash("Paciente agregado correctamente ✔")

    return render_template('registro_paciente.html')


# -----------------------------
# REGISTRO MEDICO
# -----------------------------
@app.route('/medico', methods=['GET','POST'])
def medico():

    if request.method == 'POST':

        nombre = request.form['nombre']
        especialidad = request.form['especialidad']
        numero = request.form['numero']
        edad = request.form['edad']
        cedula = request.form['cedula']
        telefono = request.form['telefono']

        conn = get_connection()
        cursor = conn.cursor()

        sql = """
        INSERT INTO medico
        (nombre_completo, especialidad, no_medico, edad, cedula, telefono)
        VALUES (%s,%s,%s,%s,%s,%s)
        """

        values = (nombre, especialidad, numero, edad, cedula, telefono)

        cursor.execute(sql, values)
        conn.commit()

        cursor.close()
        conn.close()

        flash("Médico agregado correctamente ✔")

    return render_template('registro_medico.html')


# -----------------------------
# CONTACTO
# -----------------------------
@app.route('/contacto', methods=['GET','POST'])
def contacto():

    if request.method == 'POST':

        correo = request.form['correo']
        descripcion = request.form['descripcion']
        telefono = request.form['telefono']

        conn = get_connection()
        cursor = conn.cursor()

        sql = """
        INSERT INTO contacto
        (correo, descripcion, telefono)
        VALUES (%s,%s,%s)
        """

        values = (correo, descripcion, telefono)

        cursor.execute(sql, values)
        conn.commit()

        cursor.close()
        conn.close()

        flash("Contacto enviado correctamente ✔")

    return render_template('contacto.html')

@app.route('/mapa')
def mapa():
    return render_template('mapa.html')

@app.route('/consultar_contactos')
def consultar_contactos():
    return render_template('contactos_json.html')


@app.route('/api/pacientes')
def api_pacientes():

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM paciente")

    data = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(data)


@app.route('/api/medicos')
def api_medicos():

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM medico")

    data = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(data)

@app.route('/api/contactos')
def api_contactos():

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM contacto")

    data = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=True)