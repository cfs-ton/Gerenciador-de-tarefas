from flask import Flask, render_template, request, redirect, url_for

app = Flask(
    __name__,
    template_folder="../templates",
    static_folder="../static"
)

tarefas = []

@app.route("/")
def index():
    return render_template("index.html", tarefas=tarefas)

@app.route("/add", methods=["POST"])
def add():
    titulo = request.form.get("titulo")
    if titulo:
        tarefas.append(titulo)
    return redirect(url_for("index"))

@app.route("/delete/<int:id>")
def delete(id):
    if 0 <= id < len(tarefas):
        tarefas.pop(id)
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
