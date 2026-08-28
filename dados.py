def criar_ocorrencia(
    data,
    hora,
    veiculo_modelo,
    veiculo_placa,
    veiculo_chassi,
    veiculo_cor,
    coletivo_numero,
    coletivo_placa,
    coletivo_chassi
):
    return {
        "data": data,
        "hora": hora,

        "veiculo": {
            "modelo": veiculo_modelo,
            "placa": veiculo_placa,
            "chassi": veiculo_chassi,
            "cor": veiculo_cor
        },

        "coletivo": {
            "numero": coletivo_numero,
            "placa": coletivo_placa,
            "chassi": coletivo_chassi
        }
    }


def criar_pagamento(
    valor,
    forma,
    beneficiario,
    chave_pix=None,
    banco=None,
    agencia=None,
    conta=None
):
    return {
        "valor": valor,
        "forma": forma,
        "beneficiario": beneficiario,
        "chave_pix": chave_pix,
        "banco": banco,
        "agencia": agencia,
        "conta": conta
    }