import os
import sqlite3
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Obtiene la ruta absoluta de la carpeta donde está app.py
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# Une esa ruta con el nombre de tu base de datos
DATABASE = os.path.join(BASE_DIR, "usuarios.db")

def buscar_usuario(email, password):
    """Función auxiliar para conectar a la BD y verificar credenciales."""
    # Conectamos al archivo .db
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    
    # Buscamos un registro que coincida con el email y la contraseña
    cursor.execute(
        "SELECT id, email FROM usuarios WHERE email = ? AND password = ?", 
        (email, password)
    )
    usuario = cursor.fetchone()
    
    conn.close()
    return usuario # Devuelve None si no lo encuentra, o una tupla (id, email) si existe

@app.route('/api/login', methods=['POST'])
def login():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')

    if not email or not password:
        return jsonify({"error": "Faltan datos"}), 400

    # Consultamos a la base de datos real
    usuario_encontrado = buscar_usuario(email, password)

    if usuario_encontrado:
        # usuario_encontrado[1] contiene el email extraído de la BD
        return jsonify({
            "message": "Inicio de sesión exitoso desde la Base de Datos",
            "user": {"id": usuario_encontrado[0], "email": usuario_encontrado[1]}
        }), 200
    else:
        return jsonify({"error": "Credenciales incorrectas"}), 401

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port, debug=True)