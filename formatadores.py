from num2words import num2words


ORDINAIS = {
    2: ("SEGUNDO", "SEGUNDA"),
    3: ("TERCEIRO", "TERCEIRA"),
    4: ("QUARTO", "QUARTA")
}


def formatar_moeda(valor):
    return (
        f"{valor:,.2f}"
        .replace(",", "X")
        .replace(".", ",")
        .replace("X", ".")
    )


def valor_por_extenso(valor):
    return num2words(
        valor,
        lang="pt_BR",
        to="currency"
    )


def titulo_transigente(numero, genero):
    masculino, feminino = ORDINAIS[numero]

    if genero.upper() == "F":
        return f"{feminino} TRANSIGENTE"

    return f"{masculino} TRANSIGENTE"


def artigo_definido(genero):
    return "A" if genero.upper() == "F" else "O"


def preposicao_de(genero):
    return "da" if genero.upper() == "F" else "do"


def inscrito(genero):
    return "inscrita" if genero.upper() == "F" else "inscrito"


def domiciliado(genero):
    return "domiciliada" if genero.upper() == "F" else "domiciliado"


def encontrar_numero_transigente(transigentes, pessoa):
    for transigente in transigentes:
        if transigente["dados"]["cpf"] == pessoa["cpf"]:
            return transigente["numero"]

    return None