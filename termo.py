from regras import montar_transigentes


def criar_termo(
    empresa,
    condutor,
    proprietario,
    beneficiario,
    ocorrencia,
    pagamento,
    data_termo
):
    transigentes = montar_transigentes(
        condutor,
        proprietario,
        beneficiario
    )

    return {
        "empresa": empresa,
        "condutor": condutor,
        "proprietario": proprietario,
        "beneficiario": beneficiario,
        "transigentes": transigentes,
        "ocorrencia": ocorrencia,
        "pagamento": pagamento,
        "data_termo": data_termo
    }