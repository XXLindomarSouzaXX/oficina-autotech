from pathlib import Path
from functools import wraps

from flask import Flask, flash, redirect, render_template_string, request, session, url_for

from banco import cadastrar_usuario, inicializar_banco, pesquisar, salvar_cliente, verificar_login

app = Flask(__name__)
app.secret_key = "oficina-autotech-secret"
app.config["TEMPLATES_AUTO_RELOAD"] = True

inicializar_banco()


def render_page(filename, **context):
    file_path = Path(__file__).resolve().parent / filename
    if not file_path.exists():
        return "Página não encontrada", 404
    content = file_path.read_text(encoding="utf-8")
    return render_template_string(content, **context)


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if "usuario" not in session:
            flash("Faça login para continuar.")
            return redirect(url_for("login_page"))
        return view(*args, **kwargs)

    return wrapped


@app.route("/", methods=["GET"])
@app.route("/login", methods=["GET"])
def login_page():
    if "usuario" in session:
        return redirect(url_for("menu"))
    return render_page("index.html")


@app.route("/login", methods=["POST"])
def login():
    usuario = request.form.get("usuario", "").strip()
    senha = request.form.get("senha", "").strip()

    if verificar_login(usuario, senha):
        session["usuario"] = usuario
        return redirect(url_for("menu"))

    flash("Usuário ou senha inválidos")
    return redirect(url_for("login_page"))


@app.route("/registrar-usuario", methods=["GET"])
def pagina_registro():
    return render_page("registro.html")


@app.route("/registrar-usuario", methods=["POST"])
def registrar_usuario():
    usuario = request.form.get("usuario", "").strip()
    senha = request.form.get("senha", "").strip()

    if not usuario or not senha:
        flash("Preencha usuário e senha para cadastrar.")
        return redirect(url_for("pagina_registro"))

    if cadastrar_usuario(usuario, senha):
        flash("Usuário cadastrado com sucesso!")
        return redirect(url_for("login_page"))

    flash("Usuário já existe.")
    return redirect(url_for("pagina_registro"))


@app.route("/menu")
@login_required
def menu():
    return render_page("menu.html", usuario=session.get("usuario"))


@app.route("/cadastro", methods=["GET", "POST"])
@login_required
def cadastro():
    if request.method == "POST":
        cliente = request.form.get("cliente", "").strip()
        veiculo = request.form.get("veiculo", "").strip()
        placa = request.form.get("placa", "").strip()
        servico = request.form.get("servico", "").strip()

        if not all([cliente, veiculo, placa, servico]):
            flash("Preencha todos os campos do formulário.")
            return redirect(url_for("cadastro"))

        salvar_cliente(cliente, veiculo, placa, servico)
        flash("Cadastro realizado com sucesso!")
        return redirect(url_for("cadastro"))

    return render_page("cadastro.html")


@app.route("/pesquisa", methods=["GET", "POST"])
@login_required
def pesquisa():
    resultados = []
    termo = ""

    if request.method == "POST":
        termo = request.form.get("termo", "").strip()
        if termo:
            resultados = pesquisar(termo)
            if not resultados:
                flash("Nenhum resultado encontrado para a pesquisa.")
        else:
            flash("Informe um termo para buscar.")

    return render_page("pesquisa.html", resultados=resultados, termo=termo)


@app.route("/sobre")
@login_required
def sobre():
    return render_page("sobre.html")


@app.route("/logout")
def logout():
    session.clear()
    flash("Você saiu do sistema.")
    return redirect(url_for("login_page"))


if __name__ == "__main__":
    app.run(debug=True)
