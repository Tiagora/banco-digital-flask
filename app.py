from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# ===== Dados do banco =====
saldo = 0
limite = 500
extrato = []
numero_saques = 0
LIMITE_SAQUES = 3


@app.route("/", methods=["GET", "POST"])
def index():
    global saldo, extrato, numero_saques

    mensagem = ""

    if request.method == "POST":
        operacao = request.form.get("operacao")
        valor = float(request.form.get("valor", 0))

        if operacao == "depositar":
            if valor > 0:
                saldo += valor
                extrato.append(f"Depósito: R$ {valor:.2f}")
                mensagem = "Depósito realizado com sucesso."
            else:
                mensagem = "Valor inválido para depósito."

        elif operacao == "sacar":
            if valor <= 0:
                mensagem = "Valor inválido para saque."
            elif valor > saldo:
                mensagem = "Saldo insuficiente."
            elif valor > limite:
                mensagem = "Valor excede o limite de saque."
            elif numero_saques >= LIMITE_SAQUES:
                mensagem = "Número máximo de saques atingido."
            else:
                saldo -= valor
                extrato.append(f"Saque: R$ {valor:.2f}")
                numero_saques += 1
                mensagem = "Saque realizado com sucesso."

    return render_template(
        "index.html",
        saldo=saldo,
        extrato=extrato,
        mensagem=mensagem
    )


if __name__ == "__main__":
    app.run(debug=True)
