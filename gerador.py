from docxtpl import DocxTemplate


def gerar_documento(termo):
    documento = DocxTemplate("modelos/modelo_vsfl_teste.docx")

    contexto = {
        "empresa_nome": termo["empresa"]["nome"]
    }

    documento.render(contexto)

    caminho_saida = "saida/termo_teste.docx"

    documento.save(caminho_saida)

    return caminho_saida