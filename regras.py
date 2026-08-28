def montar_transigentes(condutor, proprietario, beneficiario):
    """
    Define a ordem das pessoas no termo.

    1º transigente = empresa
    2º transigente = condutor
    3º/4º = proprietário e/ou beneficiário, quando forem pessoas distintas
    """

    transigentes = []

    # Segundo transigente: sempre o condutor
    transigentes.append({
        "numero": 2,
        "papel": "condutor",
        "dados": condutor
    })

    # Proprietário só entra como nova pessoa se for diferente do condutor
    if proprietario["cpf"] != condutor["cpf"]:
        transigentes.append({
            "numero": len(transigentes) + 2,
            "papel": "proprietario",
            "dados": proprietario
        })

    # Beneficiário só entra como nova pessoa se ainda não estiver no termo
    cpfs_existentes = [
        transigente["dados"]["cpf"]
        for transigente in transigentes
    ]

    if beneficiario["cpf"] not in cpfs_existentes:
        transigentes.append({
            "numero": len(transigentes) + 2,
            "papel": "beneficiario",
            "dados": beneficiario
        })

    return transigentes