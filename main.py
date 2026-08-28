from empresas import EMPRESAS
from dados import criar_ocorrencia, criar_pagamento
from termo import criar_termo
from gerador import gerar_documento


empresa = EMPRESAS["vsfl"]


condutor = {
    "nome": "JOÃO DA SILVA",
    "cpf": "11111111111"
}

proprietario = {
    "nome": "MARIA DA SILVA",
    "cpf": "22222222222"
}

beneficiario = proprietario


ocorrencia = criar_ocorrencia(
    data="27/08/2026",
    hora="08:42",
    veiculo_modelo="FORD/FIESTA",
    veiculo_placa="ABC1D23",
    veiculo_chassi="123456789",
    veiculo_cor="PRETO",
    coletivo_numero="469",
    coletivo_placa="XYZ9Z99",
    coletivo_chassi="987654321"
)


pagamento = criar_pagamento(
    valor=738.33,
    forma="pix",
    beneficiario=beneficiario,
    chave_pix=beneficiario["cpf"]
)


termo = criar_termo(
    empresa=empresa,
    condutor=condutor,
    proprietario=proprietario,
    beneficiario=beneficiario,
    ocorrencia=ocorrencia,
    pagamento=pagamento,
    data_termo="27/08/2026"
)


print(termo)

arquivo = gerar_documento(termo)

print()
print("Documento gerado:")
print(arquivo)