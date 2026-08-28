from pathlib import Path
from tempfile import TemporaryDirectory
import sys

from docxtpl import DocxTemplate

from formatadores import (
    formatar_moeda,
    valor_por_extenso,
    titulo_transigente,
    artigo_definido,
    preposicao_de,
    inscrito,
    domiciliado,
    encontrar_numero_transigente
)


def obter_pasta_base():
    """
    Retorna a pasta base da aplicação.

    Durante o desenvolvimento, usa a pasta onde está este arquivo.
    Quando o programa estiver empacotado pelo PyInstaller, usa a
    pasta temporária criada para os arquivos incluídos no executável.
    """
    if getattr(
        sys,
        "frozen",
        False
    ):
        return Path(
            sys._MEIPASS
        )

    return Path(
        __file__
    ).resolve().parent


PASTA_BASE = obter_pasta_base()

PASTA_MODELOS = (
    PASTA_BASE
    / "modelos"
)


def preparar_transigente(transigente):
    pessoa = transigente["dados"]
    genero = pessoa.get("genero", "M")

    rg = pessoa.get("rg", "").strip()

    texto_rg = (
        f", RG sob o nº {rg}"
        if rg
        else ""
    )

    return {
        "numero": transigente["numero"],

        "titulo": titulo_transigente(
            transigente["numero"],
            genero
        ),

        "artigo": artigo_definido(
            genero
        ),

        "preposicao_de": preposicao_de(
            genero
        ),

        "inscrito": inscrito(
            genero
        ),

        "domiciliado": domiciliado(
            genero
        ),

        "nome": pessoa["nome"],
        "cpf": pessoa["cpf"],

        "rg": rg,
        "texto_rg": texto_rg,

        # Agora usamos o endereço já formatado,
        # e não o dicionário com os campos separados.
        "endereco": pessoa.get(
            "endereco_formatado",
            ""
        ),

        "genero": genero
    }


# ============================================================
# PAGAMENTO
# ============================================================

def criar_texto_pagamento(
    pagamento,
    beneficiario
):
    forma = pagamento["forma"].lower()

    if forma == "pix":
        return (
            f"através de transferência PIX de chave nº "
            f"{pagamento['chave_pix']}, "
            f"de propriedade "
            f"{beneficiario['preposicao_de']} "
            f"{beneficiario['titulo']}."
        )

    if forma in [
        "transferencia",
        "transferência",
        "banco"
    ]:
        return (
            f"através de transferência bancária para o banco "
            f"{pagamento['banco']}, "
            f"agência {pagamento['agencia']}, "
            f"conta {pagamento['conta']}, "
            f"de propriedade "
            f"{beneficiario['preposicao_de']} "
            f"{beneficiario['titulo']}."
        )

    return ""


# ============================================================
# CONTEXTO DO WORD
# ============================================================

def criar_contexto(termo):
    empresa = termo["empresa"]
    ocorrencia = termo["ocorrencia"]
    pagamento = termo["pagamento"]

    transigentes = [
        preparar_transigente(t)
        for t in termo["transigentes"]
    ]

    segundo = transigentes[0]

    terceiro = (
        transigentes[1]
        if len(transigentes) >= 2
        else None
    )

    quarto = (
        transigentes[2]
        if len(transigentes) >= 3
        else None
    )

    # --------------------------------------------------------
    # Descobrir posição do proprietário
    # --------------------------------------------------------

    numero_proprietario = encontrar_numero_transigente(
        termo["transigentes"],
        termo["proprietario"]
    )

    proprietario_transigente = next(
        t
        for t in transigentes
        if t["numero"] == numero_proprietario
    )

    # --------------------------------------------------------
    # Descobrir posição do beneficiário
    # --------------------------------------------------------

    numero_beneficiario = encontrar_numero_transigente(
        termo["transigentes"],
        termo["beneficiario"]
    )

    beneficiario_transigente = next(
        t
        for t in transigentes
        if t["numero"] == numero_beneficiario
    )

    # --------------------------------------------------------
    # Contexto principal
    # --------------------------------------------------------

    contexto = {

        # ====================================================
        # EMPRESA
        # ====================================================

        "empresa_nome":
            empresa["nome"],

        "empresa_cnpj":
            empresa["cnpj"],

        "empresa_endereco":
            empresa["endereco"],


        # ====================================================
        # SEGUNDO TRANSIGENTE
        # ====================================================

        "segundo_titulo":
            segundo["titulo"],

        "segundo_artigo":
            segundo["artigo"],

        "segundo_inscrito":
            segundo["inscrito"],

        "segundo_domiciliado":
            segundo["domiciliado"],

        "segundo_nome":
            segundo["nome"],

        "segundo_cpf":
            segundo["cpf"],

        "segundo_rg":
            segundo["rg"],

        "segundo_texto_rg":
            segundo["texto_rg"],

        "segundo_endereco":
            segundo["endereco"],


        # ====================================================
        # PROPRIETÁRIO
        # ====================================================

        "proprietario_titulo":
            proprietario_transigente["titulo"],

        "proprietario_preposicao":
            proprietario_transigente[
                "preposicao_de"
            ],

        "proprietario_nome":
            termo["proprietario"]["nome"],


        # ====================================================
        # OCORRÊNCIA
        # ====================================================

        "descricao_ocorrencia":
            ocorrencia["descricao"],

        "data_ocorrencia":
            ocorrencia["data"],

        "hora_ocorrencia":
            ocorrencia["hora"],


        # ====================================================
        # VEÍCULO PARTICULAR
        # ====================================================

        "veiculo_modelo":
            ocorrencia["veiculo"]["modelo"],

        "veiculo_placa":
            ocorrencia["veiculo"]["placa"],

        "veiculo_chassi":
            ocorrencia["veiculo"]["chassi"],

        "veiculo_cor":
            ocorrencia["veiculo"]["cor"],


        # ====================================================
        # COLETIVO
        # ====================================================

        "coletivo_numero":
            ocorrencia["coletivo"]["numero"],

        "coletivo_placa":
            ocorrencia["coletivo"]["placa"],

        "coletivo_chassi":
            ocorrencia["coletivo"]["chassi"],


        # ====================================================
        # PAGAMENTO
        # ====================================================

        "valor":
            formatar_moeda(
                pagamento["valor"]
            ),

        "valor_extenso":
            valor_por_extenso(
                pagamento["valor"]
            ),

        "forma_pagamento":
            pagamento["forma"],

        "texto_pagamento":
            criar_texto_pagamento(
                pagamento,
                beneficiario_transigente
            ),


        # ====================================================
        # BENEFICIÁRIO
        # ====================================================

        "beneficiario_nome":
            termo["beneficiario"]["nome"],

        "beneficiario_titulo":
            beneficiario_transigente[
                "titulo"
            ],

        "beneficiario_preposicao":
            beneficiario_transigente[
                "preposicao_de"
            ],


        # ====================================================
        # TERMO
        # ====================================================

        "data_termo":
            termo["data_termo"],


        # ====================================================
        # CONTROLE
        # ====================================================

        "quantidade_transigentes":
            len(transigentes) + 1
    }

    # --------------------------------------------------------
    # TERCEIRO TRANSIGENTE
    # --------------------------------------------------------

    if terceiro:
        contexto.update({

            "terceiro_titulo":
                terceiro["titulo"],

            "terceiro_artigo":
                terceiro["artigo"],

            "terceiro_inscrito":
                terceiro["inscrito"],

            "terceiro_domiciliado":
                terceiro["domiciliado"],

            "terceiro_nome":
                terceiro["nome"],

            "terceiro_cpf":
                terceiro["cpf"],

            "terceiro_rg":
                terceiro["rg"],

            "terceiro_texto_rg":
                terceiro["texto_rg"],

            "terceiro_endereco":
                terceiro["endereco"]
        })

    # --------------------------------------------------------
    # QUARTO TRANSIGENTE
    # --------------------------------------------------------

    if quarto:
        contexto.update({

            "quarto_titulo":
                quarto["titulo"],

            "quarto_artigo":
                quarto["artigo"],

            "quarto_inscrito":
                quarto["inscrito"],

            "quarto_domiciliado":
                quarto["domiciliado"],

            "quarto_nome":
                quarto["nome"],

            "quarto_cpf":
                quarto["cpf"],

            "quarto_rg":
                quarto["rg"],

            "quarto_texto_rg":
                quarto["texto_rg"],

            "quarto_endereco":
                quarto["endereco"]
        })

    return contexto


# ============================================================
# ESCOLHA AUTOMÁTICA DO MODELO
# ============================================================

def escolher_modelo(termo):
    empresa = termo["empresa"]["codigo"]

    quantidade = (
        len(termo["transigentes"]) + 1
    )

    nome_modelo = (
        f"{empresa}_{quantidade}.docx"
    )

    caminho = (
        PASTA_MODELOS
        / nome_modelo
    )

    if not caminho.exists():
        raise FileNotFoundError(
            f"Modelo não encontrado: {caminho}"
        )

    return caminho


# ============================================================
# NOME SUGERIDO DO ARQUIVO
# ============================================================

def sugerir_nome_arquivo(
    termo,
    extensao=".docx"
):
    nome_condutor = (
        termo["condutor"]["nome"]
        .strip()
    )

    placa = (
        termo["ocorrencia"]["veiculo"]["placa"]
        .strip()
        .upper()
    )

    nome = (
        f"TERMO - {nome_condutor} - {placa}"
    )

    # Remove caracteres que não podem ser usados
    # em nomes de arquivo no Windows.
    caracteres_invalidos = '<>:"/\\|?*'

    for caractere in caracteres_invalidos:
        nome = nome.replace(
            caractere,
            "-"
        )

    if not extensao.startswith("."):
        extensao = f".{extensao}"

    return f"{nome}{extensao}"


# ============================================================
# GERAR DOCUMENTO WORD
# ============================================================

def gerar_documento(
    termo,
    caminho_saida
):
    caminho_saida = Path(
        caminho_saida
    )

    if caminho_saida.suffix.lower() != ".docx":
        caminho_saida = caminho_saida.with_suffix(
            ".docx"
        )

    caminho_saida.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    caminho_modelo = escolher_modelo(
        termo
    )

    documento = DocxTemplate(
        caminho_modelo
    )

    contexto = criar_contexto(
        termo
    )

    documento.render(
        contexto
    )

    documento.save(
        caminho_saida
    )

    return caminho_saida


# ============================================================
# CONVERTER WORD PARA PDF
# ============================================================

def converter_docx_para_pdf(
    caminho_docx,
    caminho_pdf
):
    try:
        import win32com.client

    except ImportError as erro:
        raise RuntimeError(
            "O componente necessário para gerar PDF não está instalado. "
            "Instale a dependência 'pywin32'."
        ) from erro

    caminho_docx = Path(
        caminho_docx
    ).resolve()

    caminho_pdf = Path(
        caminho_pdf
    ).resolve()

    caminho_pdf.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    word = None
    documento = None

    try:
        word = win32com.client.DispatchEx(
            "Word.Application"
        )

        word.Visible = False
        word.DisplayAlerts = 0

        documento = word.Documents.Open(
            str(caminho_docx)
        )

        # 17 = wdFormatPDF
        documento.SaveAs(
            str(caminho_pdf),
            FileFormat=17
        )

    except Exception as erro:
        raise RuntimeError(
            "Não foi possível converter o documento para PDF. "
            "Verifique se o Microsoft Word está instalado e funcionando."
        ) from erro

    finally:
        if documento is not None:
            try:
                documento.Close(
                    SaveChanges=False
                )
            except Exception:
                pass

        if word is not None:
            try:
                word.Quit()
            except Exception:
                pass

    return caminho_pdf


# ============================================================
# GERAR SAÍDA
# ============================================================

def gerar_saida(
    termo,
    caminho_saida,
    formato
):
    formato = formato.lower().strip()
    caminho_saida = Path(
        caminho_saida
    )

    if formato == "word":
        caminho_docx = caminho_saida.with_suffix(
            ".docx"
        )

        arquivo_word = gerar_documento(
            termo,
            caminho_docx
        )

        return {
            "word": arquivo_word,
            "pdf": None
        }

    if formato == "pdf":
        caminho_pdf = caminho_saida.with_suffix(
            ".pdf"
        )

        with TemporaryDirectory() as pasta_temporaria:
            caminho_docx_temporario = (
                Path(pasta_temporaria)
                / "termo_temporario.docx"
            )

            gerar_documento(
                termo,
                caminho_docx_temporario
            )

            arquivo_pdf = converter_docx_para_pdf(
                caminho_docx_temporario,
                caminho_pdf
            )

        return {
            "word": None,
            "pdf": arquivo_pdf
        }

    if formato == "ambos":
        caminho_docx = caminho_saida.with_suffix(
            ".docx"
        )

        caminho_pdf = caminho_saida.with_suffix(
            ".pdf"
        )

        arquivo_word = gerar_documento(
            termo,
            caminho_docx
        )

        arquivo_pdf = converter_docx_para_pdf(
            arquivo_word,
            caminho_pdf
        )

        return {
            "word": arquivo_word,
            "pdf": arquivo_pdf
        }

    raise ValueError(
        "Formato de saída inválido."
    )
