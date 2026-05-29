from flask import Flask, render_template, request, redirect
import sqlite3

#Interação com o HTML do site local
app = Flask(__name__)

# --- CONFIGURAÇÃO DO BANCO DE DADOS ---
def iniciar_banco():
    conexao = sqlite3.connect("banco.db")
    cursor = conexao.cursor()

    # Criando a tabela usando comandos SQL
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS envios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            localidade TEXT NOT NULL,
            glpi TEXT NOT NULL,
            modelo TEXT NOT NULL,
            psg TEXT NOT NULL,
            insumo TEXT NOT NULL
        )
    """)

    conexao.commit()
    conexao.close()

iniciar_banco()


@app.route("/")
def home():
    conexao = sqlite3.connect("banco.db")
    cursor = conexao.cursor()

    cursor.execute("SELECT id, localidade, glpi, modelo, psg, insumo FROM envios ORDER BY id DESC")
    lista_envios = cursor.fetchall()

    cursor.execute("SELECT COUNT(*) FROM envios WHERE insumo = 'Toner'")
    total_toners = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM envios WHERE insumo = 'Kit'")
    total_kits = cursor.fetchone()[0]


    conexao.close()

    # 3. Passa esses valores para o HTML
    return render_template("index.html", dados=lista_envios, total_toners=total_toners, total_kits=total_kits)

@app.route("/excluir/<int:id>")
def excluir(id):
    conexao = sqlite3.connect("banco.db")
    cursor = conexao.cursor()
    cursor.execute("DELETE FROM envios WHERE id = ?", (id,))
    conexao.commit()
    conexao.close()
    return redirect("/")

@app.route("/cadastrar", methods=["POST"])
def cadastrar():
    localidade_detran = request.form["localidade"]
    ID_chamado = request.form["glpi"]
    modelo_impressora = request.form["modelo"]
    psg_codigo = request.form["psg"]
    tipo_insumo = request.form["tipo"]

    conexao = sqlite3.connect("banco.db")
    cursor = conexao.cursor()

    cursor.execute("""
        INSERT INTO envios (localidade, glpi, modelo, psg, insumo)
        VALUES (?, ?, ?, ?, ?)

    """, (localidade_detran, ID_chamado, modelo_impressora, psg_codigo, tipo_insumo))

    conexao.commit()
    conexao.close()

    print(f"\n✅ GRAVADO NO BANCO -> GLPI: {ID_chamado} | PSG: {psg_codigo}\n")

    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)