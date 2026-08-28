def formatar_texto_endereco(texto):
    texto = texto.strip()

    if not texto:
        return ""

    palavras_minusculas = {
        "da",
        "das",
        "de",
        "do",
        "dos",
        "e"
    }

    palavras = texto.lower().split()

    resultado = []

    for indice, palavra in enumerate(palavras):
        if (
            indice > 0
            and palavra in palavras_minusculas
        ):
            resultado.append(
                palavra
            )
        else:
            resultado.append(
                palavra.capitalize()
            )

    return " ".join(resultado)


def criar_endereco(
    logradouro,
    numero,
    bairro,
    cidade,
    uf,
    cep="",
    complemento=""
):
    return {
        "logradouro":
            formatar_texto_endereco(
                logradouro
            ),

        "numero":
            numero.strip(),

        "complemento":
            formatar_texto_endereco(
                complemento
            ),

        "bairro":
            formatar_texto_endereco(
                bairro
            ),

        "cidade":
            formatar_texto_endereco(
                cidade
            ),

        "uf":
            uf.strip().upper(),

        "cep":
            cep.strip()
    }


def formatar_endereco(endereco):
    partes = []

    # Logradouro
    if endereco["logradouro"]:
        partes.append(
            endereco["logradouro"]
        )

    # Número
    if endereco["numero"]:
        partes.append(
            endereco["numero"]
        )

    # Complemento
    if endereco["complemento"]:
        partes.append(
            endereco["complemento"]
        )

    # Bairro
    if endereco["bairro"]:
        partes.append(
            endereco["bairro"]
        )

    # CEP
    if endereco["cep"]:
        cep = endereco["cep"]

        # Remove qualquer formatação existente
        numeros_cep = "".join(
            caractere
            for caractere in cep
            if caractere.isdigit()
        )

        # Formato utilizado no termo:
        # 36.047-000
        if len(numeros_cep) == 8:
            cep = (
                f"{numeros_cep[:2]}."
                f"{numeros_cep[2:5]}-"
                f"{numeros_cep[5:]}"
            )

        partes.append(
            f"CEP {cep}"
        )

    # Cidade / UF
    cidade = endereco["cidade"]
    uf = endereco["uf"]

    if cidade and uf:
        partes.append(
            f"{cidade}/{uf}"
        )

    elif cidade:
        partes.append(
            cidade
        )

    elif uf:
        partes.append(
            uf
        )

    return ", ".join(partes)


def criar_pessoa(
    nome,
    cpf,
    endereco,
    rg="",
    genero="M"
):
    return {
        "nome": nome.upper().strip(),
        "cpf": cpf.strip(),
        "rg": rg.strip(),
        "endereco": endereco,
        "endereco_formatado": formatar_endereco(endereco),
        "genero": genero.upper()
    }


def criar_ocorrencia(
    data,
    hora,
    veiculo_modelo,
    veiculo_placa,
    veiculo_chassi,
    veiculo_cor,
    coletivo_numero,
    coletivo_placa,
    coletivo_chassi,
    descricao="conduzia"
):
    return {
        "data": data,
        "hora": hora,
        "descricao": descricao,

        "veiculo": {
            "modelo": veiculo_modelo.upper().strip(),
            "placa": veiculo_placa.upper().strip(),
            "chassi": veiculo_chassi.upper().strip(),
            "cor": veiculo_cor.strip()
        },

        "coletivo": {
            "numero": coletivo_numero.strip(),
            "placa": coletivo_placa.upper().strip(),
            "chassi": coletivo_chassi.upper().strip()
        }
    }


def criar_pagamento(
    valor,
    forma,
    beneficiario,
    chave_pix="",
    banco="",
    agencia="",
    conta=""
):
    return {
        "valor": float(valor),
        "forma": forma.lower(),
        "beneficiario": beneficiario,
        "chave_pix": chave_pix.strip(),
        "banco": banco.strip(),
        "agencia": agencia.strip(),
        "conta": conta.strip()
    }