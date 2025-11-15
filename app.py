from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect("recetario.db")
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/")
def index():
    conn = get_db()
    recetas = conn.execute("SELECT * FROM recetas").fetchall()
    conn.close()
    return render_template("index.html", recetas=recetas)

@app.route("/agregar", methods=["GET", "POST"])
def agregar():
    if request.method == "POST":
        titulo = request.form["titulo"]
        descripcion = request.form["descripcion"]
        imagen = request.form["imagen"]

        conn = get_db()
        conn.execute(
            "INSERT INTO recetas (titulo, descripcion, imagen) VALUES (?, ?, ?)",
            (titulo, descripcion, imagen)
        )
        conn.commit()
        conn.close()

        return redirect(url_for("index"))

    return render_template("agregar.html")

@app.route("/receta/<int:id>")
def receta(id):
    conn = get_db()
    receta = conn.execute("SELECT * FROM recetas WHERE id = ?", (id,)).fetchone()
    conn.close()
    return render_template("receta.html", receta=receta)

@app.route("/eliminar/<int:id>")
def eliminar(id):
    conn = get_db()
    conn.execute("DELETE FROM recetas WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)

