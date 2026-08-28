def montar_transigentes(condutor, proprietario, beneficiario):
    transigentes = []

    # 2º transigente: sempre o condutor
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

    # Beneficiário só entra se for outra pessoa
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