import os
import socket
import pymysql
from flask import Flask, request, redirect, render_template_string

app = Flask(__name__)

DB_HOST = os.environ.get("DB_HOST", "127.0.0.1")
DB_USER = os.environ.get("DB_USER", "app_user")
DB_PASS = os.environ.get("DB_PASS", "utfpr2026")
DB_NAME = os.environ.get("DB_NAME", "utfpr_db")

HTML = """
<!doctype html>
<html lang="pt-br">
<head>
  <meta charset="utf-8">
  <title>Projeto IaC - UTFPR</title>
  <style>
    body { font-family: sans-serif; max-width: 640px; margin: 40px auto; padding: 0 16px; }
    form { display: flex; gap: 8px; margin-bottom: 24px; }
    input { flex: 1; padding: 8px; }
    button { padding: 8px 16px; cursor: pointer; }
    table { width: 100%; border-collapse: collapse; }
    th, td { border: 1px solid #ccc; padding: 8px; text-align: left; }
  </style>
</head>
<body>
  <h2>Gerência de Configuração e IaC - UTFPR</h2>
  <p><strong>Servidor de Aplicação:</strong> {{ hostname }} | <strong>Banco de Dados:</strong> {{ db_host }}</p>
  <form method="post" action="/adicionar">
    <input type="text" name="descricao" placeholder="Digite um registro para persistir no banco" required>
    <button type="submit">Salvar</button>
  </form>
  <table>
    <thead>
      <tr><th>ID</th><th>Descrição</th><th>Criado em</th></tr>
    </thead>
    <tbody>
      {% for item in itens %}
      <tr>
        <td>{{ item.id }}</td>
        <td>{{ item.descricao }}</td>
        <td>{{ item.criado_em }}</td>
      </tr>
      {% endfor %}
    </tbody>
  </table>
</body>
</html>
"""

def get_conn():
    return pymysql.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASS,
        database=DB_NAME,
        cursorclass=pymysql.cursors.DictCursor,
        autocommit=True
    )

def init_db():
    conn = get_conn()
    with conn.cursor() as cur:
        cur.execute("""
            CREATE TABLE IF NOT EXISTS registros (
                id INT AUTO_INCREMENT PRIMARY KEY,
                descricao VARCHAR(255) NOT NULL,
                criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
    conn.close()

@app.route("/", methods=["GET"])
def index():
    init_db()
    conn = get_conn()
    with conn.cursor() as cur:
        cur.execute("SELECT id, descricao, criado_em FROM registros ORDER BY id DESC")
        itens = cur.fetchall()
    conn.close()
    return render_template_string(HTML, itens=itens, hostname=socket.gethostname(), db_host=DB_HOST)

@app.route("/adicionar", methods=["POST"])
def adicionar():
    descricao = request.form.get("descricao", "").strip()
    if descricao:
        init_db()
        conn = get_conn()
        with conn.cursor() as cur:
            cur.execute("INSERT INTO registros (descricao) VALUES (%s)", (descricao,))
        conn.close()
    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
