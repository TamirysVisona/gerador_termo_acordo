import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from pathlib import Path
from datetime import datetime, date
import os
import re

from empresas import EMPRESAS

from dados import (
    criar_pessoa,
    criar_endereco,
    criar_ocorrencia,
    criar_pagamento
)

from termo import criar_termo
from gerador import gerar_saida, sugerir_nome_arquivo


class GeradorTermosApp:
    def __init__(self, root):
        self.root = root

        self.root.title("Gerador de Termos de Acordo — v1.0.0")
        self.root.geometry("1280x860")
        self.root.minsize(1100, 720)

        self.configurar_icone()
        self.configurar_estilo()
        self.criar_area_rolagem()
        self.criar_interface()

    # =========================================================
    # ÍCONE
    # =========================================================

    def configurar_icone(self):
        try:
            import sys

            if getattr(
                sys,
                "frozen",
                False
            ):
                pasta_base = Path(
                    sys._MEIPASS
                )
            else:
                pasta_base = Path(
                    __file__
                ).resolve().parent

            caminho_icone = (
                pasta_base
                / "assets"
                / "gerador_termos.ico"
            )

            if caminho_icone.exists():
                self.root.iconbitmap(
                    str(caminho_icone)
                )

        except Exception:
            # O ícone é apenas visual.
            # Uma falha nele não deve impedir o programa de abrir.
            pass

    # =========================================================
    # ESTILO
    # =========================================================

    def configurar_estilo(self):
        estilo = ttk.Style()

        try:
            estilo.theme_use("vista")
        except tk.TclError:
            pass

        estilo.configure(
            "Titulo.TLabel",
            font=("Segoe UI", 18, "bold")
        )

        estilo.configure(
            "Secao.TLabelframe.Label",
            font=("Segoe UI", 10, "bold")
        )

        estilo.configure(
            "Gerar.TButton",
            font=("Segoe UI", 11, "bold")
        )

    # =========================================================
    # ROLAGEM
    # =========================================================

    def criar_area_rolagem(self):
        self.canvas = tk.Canvas(
            self.root,
            highlightthickness=0
        )

        self.scrollbar = ttk.Scrollbar(
            self.root,
            orient="vertical",
            command=self.canvas.yview
        )

        self.container = ttk.Frame(
            self.canvas,
            padding=15
        )

        self.janela_canvas = self.canvas.create_window(
            (0, 0),
            window=self.container,
            anchor="nw"
        )

        self.container.bind(
            "<Configure>",
            self.atualizar_scroll
        )

        self.canvas.bind(
            "<Configure>",
            self.ajustar_largura_container
        )

        self.canvas.configure(
            yscrollcommand=self.scrollbar.set
        )

        self.canvas.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.scrollbar.pack(
            side="right",
            fill="y"
        )

        self.canvas.bind_all(
            "<MouseWheel>",
            self.rolar_mouse
        )

    def atualizar_scroll(self, event=None):
        self.canvas.configure(
            scrollregion=self.canvas.bbox("all")
        )

    def ajustar_largura_container(self, event):
        self.canvas.itemconfigure(
            self.janela_canvas,
            width=event.width
        )

    def rolar_mouse(self, event):
        self.canvas.yview_scroll(
            int(-1 * (event.delta / 120)),
            "units"
        )

    # =========================================================
    # INTERFACE
    # =========================================================

    def criar_interface(self):
        self.container.columnconfigure(0, weight=1)
        self.container.columnconfigure(1, weight=1)

        titulo = ttk.Label(
            self.container,
            text="Gerador de Termos de Acordo",
            style="Titulo.TLabel"
        )

        titulo.grid(
            row=0,
            column=0,
            columnspan=2,
            pady=(0, 2)
        )

        versao = ttk.Label(
            self.container,
            text="v1.0.0",
            foreground="#666666"
        )

        versao.grid(
            row=0,
            column=1,
            sticky="e",
            padx=(0, 8),
            pady=(0, 2)
        )

        # -----------------------------------------------------
        # 1. EMPRESA
        # -----------------------------------------------------

        frame_empresa = self.criar_secao(
            self.container,
            "1. Empresa responsável"
        )

        frame_empresa.grid(
            row=1,
            column=0,
            columnspan=2,
            sticky="ew",
            padx=5,
            pady=6
        )

        ttk.Label(
            frame_empresa,
            text="Empresa:"
        ).grid(
            row=0,
            column=0,
            sticky="w",
            padx=8,
            pady=8
        )

        self.empresa_var = tk.StringVar()

        nomes_empresas = [
            empresa["nome_exibicao"]
            for empresa in EMPRESAS.values()
        ]

        self.combo_empresa = ttk.Combobox(
            frame_empresa,
            textvariable=self.empresa_var,
            values=nomes_empresas,
            state="readonly",
            width=38
        )

        self.combo_empresa.grid(
            row=0,
            column=1,
            sticky="w",
            padx=8,
            pady=8
        )

        self.combo_empresa.current(0)

        # -----------------------------------------------------
        # 2. CONDUTOR
        # -----------------------------------------------------

        self.frame_condutor = self.criar_secao(
            self.container,
            "2. Segundo transigente — Condutor"
        )

        self.frame_condutor.grid(
            row=2,
            column=0,
            sticky="nsew",
            padx=(5, 7),
            pady=6
        )

        self.condutor = self.criar_campos_pessoa(
            self.frame_condutor
        )

        # -----------------------------------------------------
        # 3. PROPRIETÁRIO
        # -----------------------------------------------------

        self.frame_proprietario = self.criar_secao(
            self.container,
            "3. Proprietário do veículo"
        )

        self.frame_proprietario.grid(
            row=2,
            column=1,
            sticky="nsew",
            padx=(7, 5),
            pady=6
        )

        self.condutor_proprietario_var = tk.BooleanVar(
            value=False
        )

        ttk.Checkbutton(
            self.frame_proprietario,
            text="O condutor também é o proprietário do veículo",
            variable=self.condutor_proprietario_var,
            command=self.atualizar_proprietario
        ).grid(
            row=0,
            column=0,
            columnspan=4,
            sticky="w",
            padx=8,
            pady=(5, 10)
        )

        self.frame_dados_proprietario = ttk.Frame(
            self.frame_proprietario
        )

        self.frame_dados_proprietario.grid(
            row=1,
            column=0,
            columnspan=4,
            sticky="ew"
        )

        self.proprietario = self.criar_campos_pessoa(
            self.frame_dados_proprietario
        )

        # -----------------------------------------------------
        # 4. BENEFICIÁRIO
        # -----------------------------------------------------

        self.frame_beneficiario = self.criar_secao(
            self.container,
            "4. Beneficiário do pagamento"
        )

        self.frame_beneficiario.grid(
            row=3,
            column=0,
            columnspan=2,
            sticky="ew",
            padx=5,
            pady=6
        )

        self.frame_beneficiario.columnconfigure(
            1,
            weight=1
        )

        frame_tipo_beneficiario = ttk.Frame(
            self.frame_beneficiario
        )

        frame_tipo_beneficiario.grid(
            row=0,
            column=0,
            sticky="nw",
            padx=8,
            pady=8
        )

        ttk.Label(
            frame_tipo_beneficiario,
            text="Quem receberá?"
        ).grid(
            row=0,
            column=0,
            columnspan=3,
            sticky="w",
            pady=(0, 10)
        )

        self.beneficiario_tipo_var = tk.StringVar(
            value="proprietario"
        )

        ttk.Radiobutton(
            frame_tipo_beneficiario,
            text="Condutor",
            value="condutor",
            variable=self.beneficiario_tipo_var,
            command=self.atualizar_beneficiario
        ).grid(
            row=1,
            column=0,
            sticky="w",
            padx=(0, 15)
        )

        ttk.Radiobutton(
            frame_tipo_beneficiario,
            text="Proprietário",
            value="proprietario",
            variable=self.beneficiario_tipo_var,
            command=self.atualizar_beneficiario
        ).grid(
            row=1,
            column=1,
            sticky="w",
            padx=(0, 15)
        )

        ttk.Radiobutton(
            frame_tipo_beneficiario,
            text="Outra pessoa",
            value="outro",
            variable=self.beneficiario_tipo_var,
            command=self.atualizar_beneficiario
        ).grid(
            row=1,
            column=2,
            sticky="w"
        )

        self.frame_outro_beneficiario = ttk.LabelFrame(
            self.frame_beneficiario,
            text="Dados do beneficiário",
            padding=8
        )

        self.frame_outro_beneficiario.grid(
            row=0,
            column=1,
            sticky="ew",
            padx=8,
            pady=8
        )

        self.outro_beneficiario = self.criar_campos_pessoa(
            self.frame_outro_beneficiario
        )

        self.frame_outro_beneficiario.grid_remove()

        # -----------------------------------------------------
        # 5. OCORRÊNCIA
        # -----------------------------------------------------

        frame_ocorrencia = self.criar_secao(
            self.container,
            "5. Ocorrência"
        )

        frame_ocorrencia.grid(
            row=4,
            column=0,
            sticky="nsew",
            padx=(5, 7),
            pady=6
        )

        self.data_ocorrencia = self.criar_campo(
            frame_ocorrencia,
            0,
            "Data:",
            largura=15
        )

        self.hora_ocorrencia = self.criar_campo(
            frame_ocorrencia,
            1,
            "Hora:",
            largura=10
        )

        self.data_ocorrencia.bind(
            "<KeyRelease>",
            self.formatar_data_evento
        )

        self.hora_ocorrencia.bind(
            "<KeyRelease>",
            self.formatar_hora_evento
        )

        ttk.Label(
            frame_ocorrencia,
            text="Situação:"
        ).grid(
            row=2,
            column=0,
            sticky="w",
            padx=8,
            pady=6
        )

        self.descricao_ocorrencia = ttk.Combobox(
            frame_ocorrencia,
            values=[
                "conduzia",
                "mantinha estacionado"
            ],
            width=28
        )

        self.descricao_ocorrencia.grid(
            row=2,
            column=1,
            sticky="w",
            padx=8,
            pady=6
        )

        self.descricao_ocorrencia.set(
            "conduzia"
        )

        # -----------------------------------------------------
        # 6. VEÍCULO PARTICULAR
        # -----------------------------------------------------

        frame_veiculo = self.criar_secao(
            self.container,
            "6. Veículo particular"
        )

        frame_veiculo.grid(
            row=4,
            column=1,
            sticky="nsew",
            padx=(7, 5),
            pady=6
        )

        self.veiculo_modelo = self.criar_campo(
            frame_veiculo,
            0,
            "Modelo:",
            largura=30
        )

        self.veiculo_placa = self.criar_campo(
            frame_veiculo,
            1,
            "Placa:",
            largura=12
        )

        self.veiculo_chassi = self.criar_campo(
            frame_veiculo,
            2,
            "Chassi:",
            largura=25
        )

        self.veiculo_cor = self.criar_campo(
            frame_veiculo,
            3,
            "Cor:",
            largura=18
        )

        self.veiculo_placa.bind(
            "<KeyRelease>",
            self.maiusculas_evento
        )

        self.veiculo_chassi.bind(
            "<KeyRelease>",
            self.maiusculas_evento
        )

        # -----------------------------------------------------
        # 7. COLETIVO
        # -----------------------------------------------------

        frame_coletivo = self.criar_secao(
            self.container,
            "7. Coletivo"
        )

        frame_coletivo.grid(
            row=5,
            column=0,
            sticky="nsew",
            padx=(5, 7),
            pady=6
        )

        self.coletivo_numero = self.criar_campo(
            frame_coletivo,
            0,
            "Número:",
            largura=10
        )

        self.coletivo_placa = self.criar_campo(
            frame_coletivo,
            1,
            "Placa:",
            largura=12
        )

        self.coletivo_chassi = self.criar_campo(
            frame_coletivo,
            2,
            "Chassi:",
            largura=25
        )

        self.coletivo_placa.bind(
            "<KeyRelease>",
            self.maiusculas_evento
        )

        self.coletivo_chassi.bind(
            "<KeyRelease>",
            self.maiusculas_evento
        )

        # -----------------------------------------------------
        # 8. PAGAMENTO
        # -----------------------------------------------------

        frame_pagamento = self.criar_secao(
            self.container,
            "8. Pagamento"
        )

        frame_pagamento.grid(
            row=5,
            column=1,
            sticky="nsew",
            padx=(7, 5),
            pady=6
        )

        self.valor = self.criar_campo(
            frame_pagamento,
            0,
            "Valor:",
            largura=18
        )

        ttk.Label(
            frame_pagamento,
            text="Forma:"
        ).grid(
            row=1,
            column=0,
            sticky="w",
            padx=8,
            pady=6
        )

        self.forma_pagamento_var = tk.StringVar(
            value="pix"
        )

        self.combo_forma_pagamento = ttk.Combobox(
            frame_pagamento,
            textvariable=self.forma_pagamento_var,
            values=[
                "pix",
                "transferencia"
            ],
            state="readonly",
            width=18
        )

        self.combo_forma_pagamento.grid(
            row=1,
            column=1,
            sticky="w",
            padx=8,
            pady=6
        )

        self.combo_forma_pagamento.bind(
            "<<ComboboxSelected>>",
            self.atualizar_pagamento
        )

        self.frame_pix = ttk.LabelFrame(
            frame_pagamento,
            text="PIX",
            padding=6
        )

        self.frame_pix.grid(
            row=2,
            column=0,
            columnspan=2,
            sticky="ew",
            padx=5,
            pady=5
        )

        self.chave_pix = self.criar_campo(
            self.frame_pix,
            0,
            "Chave PIX:",
            largura=30
        )

        self.frame_banco = ttk.LabelFrame(
            frame_pagamento,
            text="Transferência bancária",
            padding=6
        )

        self.frame_banco.grid(
            row=3,
            column=0,
            columnspan=2,
            sticky="ew",
            padx=5,
            pady=5
        )

        self.banco = self.criar_campo(
            self.frame_banco,
            0,
            "Banco:",
            largura=25
        )

        self.agencia = self.criar_campo(
            self.frame_banco,
            1,
            "Agência:",
            largura=15
        )

        self.conta = self.criar_campo(
            self.frame_banco,
            2,
            "Conta:",
            largura=20
        )

        self.frame_banco.grid_remove()

        # -----------------------------------------------------
        # 9. TERMO
        # -----------------------------------------------------

        frame_termo = self.criar_secao(
            self.container,
            "9. Termo"
        )

        frame_termo.grid(
            row=6,
            column=0,
            columnspan=2,
            sticky="ew",
            padx=5,
            pady=6
        )

        ttk.Label(
            frame_termo,
            text="Data do termo:"
        ).grid(
            row=0,
            column=0,
            sticky="w",
            padx=8,
            pady=6
        )

        agora = datetime.now()

        meses = [
            "",
            "janeiro",
            "fevereiro",
            "março",
            "abril",
            "maio",
            "junho",
            "julho",
            "agosto",
            "setembro",
            "outubro",
            "novembro",
            "dezembro"
        ]

        data_formatada = (
            f"{agora.day} de "
            f"{meses[agora.month]} de "
            f"{agora.year}"
        )

        self.data_termo_var = tk.StringVar(
            value=data_formatada
        )

        self.data_termo = ttk.Entry(
            frame_termo,
            textvariable=self.data_termo_var,
            state="readonly",
            width=28
        )

        self.data_termo.grid(
            row=0,
            column=1,
            sticky="w",
            padx=8,
            pady=6
        )

        # -----------------------------------------------------
        # 10. FORMATO DO ARQUIVO
        # -----------------------------------------------------

        frame_formato = self.criar_secao(
            self.container,
            "10. Formato do arquivo"
        )

        frame_formato.grid(
            row=7,
            column=0,
            columnspan=2,
            sticky="ew",
            padx=5,
            pady=6
        )

        self.formato_saida_var = tk.StringVar(
            value="word"
        )

        ttk.Radiobutton(
            frame_formato,
            text="Word (.docx)",
            variable=self.formato_saida_var,
            value="word"
        ).grid(
            row=0,
            column=0,
            sticky="w",
            padx=8,
            pady=6
        )

        ttk.Radiobutton(
            frame_formato,
            text="PDF (.pdf)",
            variable=self.formato_saida_var,
            value="pdf"
        ).grid(
            row=0,
            column=1,
            sticky="w",
            padx=8,
            pady=6
        )

        ttk.Radiobutton(
            frame_formato,
            text="Word + PDF",
            variable=self.formato_saida_var,
            value="ambos"
        ).grid(
            row=0,
            column=2,
            sticky="w",
            padx=8,
            pady=6
        )

        # -----------------------------------------------------
        # BOTÕES
        # -----------------------------------------------------

        frame_botao = ttk.Frame(
            self.container
        )

        frame_botao.grid(
            row=8,
            column=0,
            columnspan=2,
            pady=(15, 25)
        )

        ttk.Button(
            frame_botao,
            text="Limpar formulário",
            command=self.limpar_formulario
        ).pack(
            side="left",
            padx=(0, 10),
            ipadx=18,
            ipady=10
        )

        ttk.Button(
            frame_botao,
            text="Gerar Termo",
            command=self.gerar,
            style="Gerar.TButton"
        ).pack(
            side="left",
            ipadx=45,
            ipady=10
        )

    # =========================================================
    # COMPONENTES
    # =========================================================

    def criar_secao(self, pai, titulo):
        return ttk.LabelFrame(
            pai,
            text=titulo,
            padding=10,
            style="Secao.TLabelframe"
        )

    def criar_campo(
        self,
        frame,
        linha,
        texto,
        largura=30
    ):
        ttk.Label(
            frame,
            text=texto
        ).grid(
            row=linha,
            column=0,
            sticky="w",
            padx=8,
            pady=6
        )

        entrada = ttk.Entry(
            frame,
            width=largura
        )

        entrada.grid(
            row=linha,
            column=1,
            sticky="w",
            padx=8,
            pady=6
        )

        return entrada

    def criar_campos_pessoa(self, frame):
        campos = {}

        ttk.Label(
            frame,
            text="Nome:"
        ).grid(
            row=0,
            column=0,
            sticky="w",
            padx=8,
            pady=5
        )

        campos["nome"] = ttk.Entry(
            frame,
            width=28
        )

        campos["nome"].grid(
            row=0,
            column=1,
            sticky="w",
            padx=8,
            pady=5
        )

        ttk.Label(
            frame,
            text="CPF:"
        ).grid(
            row=0,
            column=2,
            sticky="w",
            padx=8,
            pady=5
        )

        campos["cpf"] = ttk.Entry(
            frame,
            width=18
        )

        campos["cpf"].grid(
            row=0,
            column=3,
            sticky="w",
            padx=8,
            pady=5
        )

        campos["cpf"].bind(
            "<KeyRelease>",
            self.formatar_cpf_evento
        )

        ttk.Label(
            frame,
            text="RG (opcional):"
        ).grid(
            row=1,
            column=0,
            sticky="w",
            padx=8,
            pady=5
        )

        campos["rg"] = ttk.Entry(
            frame,
            width=18
        )

        campos["rg"].grid(
            row=1,
            column=1,
            sticky="w",
            padx=8,
            pady=5
        )

        ttk.Label(
            frame,
            text="Gênero:"
        ).grid(
            row=1,
            column=2,
            sticky="w",
            padx=8,
            pady=5
        )

        genero = ttk.Combobox(
            frame,
            values=[
                "Masculino",
                "Feminino"
            ],
            state="readonly",
            width=18
        )

        genero.grid(
            row=1,
            column=3,
            sticky="w",
            padx=8,
            pady=5
        )

        genero.current(0)

        campos["genero"] = genero

        ttk.Separator(
            frame,
            orient="horizontal"
        ).grid(
            row=2,
            column=0,
            columnspan=4,
            sticky="ew",
            padx=8,
            pady=(8, 8)
        )

        ttk.Label(
            frame,
            text="Logradouro:"
        ).grid(
            row=3,
            column=0,
            sticky="w",
            padx=8,
            pady=5
        )

        campos["logradouro"] = ttk.Entry(
            frame,
            width=28
        )

        campos["logradouro"].grid(
            row=3,
            column=1,
            sticky="w",
            padx=8,
            pady=5
        )

        ttk.Label(
            frame,
            text="Número:"
        ).grid(
            row=3,
            column=2,
            sticky="w",
            padx=8,
            pady=5
        )

        campos["numero"] = ttk.Entry(
            frame,
            width=12
        )

        campos["numero"].grid(
            row=3,
            column=3,
            sticky="w",
            padx=8,
            pady=5
        )

        ttk.Label(
            frame,
            text="Complemento:"
        ).grid(
            row=4,
            column=0,
            sticky="w",
            padx=8,
            pady=5
        )

        campos["complemento"] = ttk.Entry(
            frame,
            width=28
        )

        campos["complemento"].grid(
            row=4,
            column=1,
            sticky="w",
            padx=8,
            pady=5
        )

        ttk.Label(
            frame,
            text="Bairro:"
        ).grid(
            row=4,
            column=2,
            sticky="w",
            padx=8,
            pady=5
        )

        campos["bairro"] = ttk.Entry(
            frame,
            width=22
        )

        campos["bairro"].grid(
            row=4,
            column=3,
            sticky="w",
            padx=8,
            pady=5
        )

        ttk.Label(
            frame,
            text="Cidade:"
        ).grid(
            row=5,
            column=0,
            sticky="w",
            padx=8,
            pady=5
        )

        campos["cidade"] = ttk.Entry(
            frame,
            width=28
        )

        campos["cidade"].grid(
            row=5,
            column=1,
            sticky="w",
            padx=8,
            pady=5
        )

        ttk.Label(
            frame,
            text="UF:"
        ).grid(
            row=5,
            column=2,
            sticky="w",
            padx=8,
            pady=5
        )

        campos["uf"] = ttk.Combobox(
            frame,
            values=[
                "AC", "AL", "AP", "AM", "BA",
                "CE", "DF", "ES", "GO", "MA",
                "MT", "MS", "MG", "PA", "PB",
                "PR", "PE", "PI", "RJ", "RN",
                "RS", "RO", "RR", "SC", "SP",
                "SE", "TO"
            ],
            state="readonly",
            width=8
        )

        campos["uf"].grid(
            row=5,
            column=3,
            sticky="w",
            padx=8,
            pady=5
        )

        campos["uf"].set("MG")

        ttk.Label(
            frame,
            text="CEP (opcional):"
        ).grid(
            row=6,
            column=0,
            sticky="w",
            padx=8,
            pady=5
        )

        campos["cep"] = ttk.Entry(
            frame,
            width=15
        )

        campos["cep"].grid(
            row=6,
            column=1,
            sticky="w",
            padx=8,
            pady=5
        )

        campos["cep"].bind(
            "<KeyRelease>",
            self.formatar_cep_evento
        )

        return campos


    # =========================================================
    # MÁSCARAS
    # =========================================================

    def formatar_cpf_evento(self, event):
        entry = event.widget

        numeros = re.sub(
            r"\D",
            "",
            entry.get()
        )[:11]

        texto = numeros

        if len(numeros) > 3:
            texto = (
                numeros[:3]
                + "."
                + numeros[3:]
            )

        if len(numeros) > 6:
            texto = (
                numeros[:3]
                + "."
                + numeros[3:6]
                + "."
                + numeros[6:]
            )

        if len(numeros) > 9:
            texto = (
                numeros[:3]
                + "."
                + numeros[3:6]
                + "."
                + numeros[6:9]
                + "-"
                + numeros[9:]
            )

        entry.delete(
            0,
            tk.END
        )

        entry.insert(
            0,
            texto
        )

    def formatar_cep_evento(self, event):
        entry = event.widget

        numeros = re.sub(
            r"\D",
            "",
            entry.get()
        )[:8]

        if len(numeros) <= 5:
            texto = numeros
        else:
            texto = (
                numeros[:5]
                + "-"
                + numeros[5:]
            )

        entry.delete(
            0,
            tk.END
        )

        entry.insert(
            0,
            texto
        )

    def formatar_data_evento(self, event):
        entry = event.widget

        numeros = re.sub(
            r"\D",
            "",
            entry.get()
        )[:8]

        if len(numeros) <= 2:
            texto = numeros

        elif len(numeros) <= 4:
            texto = (
                numeros[:2]
                + "/"
                + numeros[2:]
            )

        else:
            texto = (
                numeros[:2]
                + "/"
                + numeros[2:4]
                + "/"
                + numeros[4:]
            )

        entry.delete(
            0,
            tk.END
        )

        entry.insert(
            0,
            texto
        )

    def formatar_hora_evento(self, event):
        entry = event.widget

        numeros = re.sub(
            r"\D",
            "",
            entry.get()
        )[:4]

        if len(numeros) <= 2:
            texto = numeros
        else:
            texto = (
                numeros[:2]
                + ":"
                + numeros[2:]
            )

        entry.delete(
            0,
            tk.END
        )

        entry.insert(
            0,
            texto
        )

    def maiusculas_evento(self, event):
        entry = event.widget

        texto = entry.get().upper()

        entry.delete(
            0,
            tk.END
        )

        entry.insert(
            0,
            texto
        )

    # =========================================================
    # INTERAÇÕES
    # =========================================================

    def limpar_campos_pessoa(self, campos):
        for nome_campo in [
            "nome",
            "cpf",
            "rg",
            "logradouro",
            "numero",
            "complemento",
            "bairro",
            "cidade",
            "cep"
        ]:
            campos[nome_campo].delete(
                0,
                tk.END
            )

        campos["genero"].set(
            "Masculino"
        )

        campos["uf"].set(
            "MG"
        )

    def limpar_formulario(self):
        confirmar = messagebox.askyesno(
            "Limpar formulário",
            (
                "Deseja apagar todos os dados preenchidos "
                "e iniciar um novo termo?"
            ),
            parent=self.root
        )

        if not confirmar:
            return

        self.combo_empresa.current(
            0
        )

        self.limpar_campos_pessoa(
            self.condutor
        )

        self.limpar_campos_pessoa(
            self.proprietario
        )

        self.limpar_campos_pessoa(
            self.outro_beneficiario
        )

        self.condutor_proprietario_var.set(
            False
        )

        self.beneficiario_tipo_var.set(
            "proprietario"
        )

        self.data_ocorrencia.delete(
            0,
            tk.END
        )

        self.hora_ocorrencia.delete(
            0,
            tk.END
        )

        self.descricao_ocorrencia.set(
            "conduzia"
        )

        for campo in [
            self.veiculo_modelo,
            self.veiculo_placa,
            self.veiculo_chassi,
            self.veiculo_cor
        ]:
            campo.delete(
                0,
                tk.END
            )

        for campo in [
            self.coletivo_numero,
            self.coletivo_placa,
            self.coletivo_chassi
        ]:
            campo.delete(
                0,
                tk.END
            )

        self.valor.delete(
            0,
            tk.END
        )

        self.forma_pagamento_var.set(
            "pix"
        )

        self.formato_saida_var.set(
            "word"
        )

        self.chave_pix.delete(
            0,
            tk.END
        )

        for campo in [
            self.banco,
            self.agencia,
            self.conta
        ]:
            campo.delete(
                0,
                tk.END
            )

        agora = datetime.now()

        meses = [
            "",
            "janeiro",
            "fevereiro",
            "março",
            "abril",
            "maio",
            "junho",
            "julho",
            "agosto",
            "setembro",
            "outubro",
            "novembro",
            "dezembro"
        ]

        self.data_termo_var.set(
            (
                f"{agora.day} de "
                f"{meses[agora.month]} de "
                f"{agora.year}"
            )
        )

        self.atualizar_proprietario()
        self.atualizar_beneficiario()
        self.atualizar_pagamento()

        self.canvas.yview_moveto(
            0
        )

        self.condutor["nome"].focus_set()

    def atualizar_proprietario(self):
        if self.condutor_proprietario_var.get():
            self.frame_dados_proprietario.grid_remove()
        else:
            self.frame_dados_proprietario.grid()

        self.atualizar_beneficiario()

    def atualizar_beneficiario(self):
        if (
            self.beneficiario_tipo_var.get()
            == "outro"
        ):
            self.frame_outro_beneficiario.grid()
        else:
            self.frame_outro_beneficiario.grid_remove()

    def atualizar_pagamento(self, event=None):
        if (
            self.forma_pagamento_var.get()
            == "pix"
        ):
            self.frame_pix.grid()
            self.frame_banco.grid_remove()
        else:
            self.frame_pix.grid_remove()
            self.frame_banco.grid()

    # =========================================================
    # CPF
    # =========================================================

    def cpf_valido(self, cpf):
        cpf = re.sub(
            r"\D",
            "",
            cpf
        )

        if len(cpf) != 11:
            return False

        if cpf == cpf[0] * 11:
            return False

        soma = 0

        for i in range(9):
            soma += (
                int(cpf[i])
                * (10 - i)
            )

        resto = soma % 11

        primeiro_digito = (
            0
            if resto < 2
            else 11 - resto
        )

        if primeiro_digito != int(cpf[9]):
            return False

        soma = 0

        for i in range(10):
            soma += (
                int(cpf[i])
                * (11 - i)
            )

        resto = soma % 11

        segundo_digito = (
            0
            if resto < 2
            else 11 - resto
        )

        if segundo_digito != int(cpf[10]):
            return False

        return True

    def normalizar_cpf(self, cpf):
        return re.sub(
            r"\D",
            "",
            cpf
        )

    # =========================================================
    # PESSOAS / ENDEREÇOS
    # =========================================================

    def obter_pessoa(self, campos):
        genero = (
            "F"
            if campos["genero"].get()
            == "Feminino"
            else "M"
        )

        endereco = criar_endereco(
            logradouro=campos["logradouro"].get().strip(),
            numero=campos["numero"].get().strip(),
            complemento=campos["complemento"].get().strip(),
            bairro=campos["bairro"].get().strip(),
            cidade=campos["cidade"].get().strip(),
            uf=campos["uf"].get().strip(),
            cep=campos["cep"].get().strip()
        )

        return criar_pessoa(
            nome=campos["nome"].get().strip(),
            cpf=campos["cpf"].get().strip(),
            rg=campos["rg"].get().strip(),
            endereco=endereco,
            genero=genero
        )

    def validar_pessoa(
        self,
        pessoa,
        descricao
    ):
        nome = pessoa["nome"].strip()

        if not nome:
            raise ValueError(
                f"Informe o nome do {descricao}."
            )

        if not re.search(
            r"[A-Za-zÀ-ÿ]",
            nome
        ):
            raise ValueError(
                f"Informe um nome válido para o {descricao}."
            )

        cpf = pessoa["cpf"].strip()

        if not cpf:
            raise ValueError(
                f"Informe o CPF do {descricao}."
            )

        if not self.cpf_valido(cpf):
            raise ValueError(
                f"O CPF informado para o {descricao} não é válido."
            )

        endereco = pessoa["endereco"]

        if not endereco["logradouro"]:
            raise ValueError(
                f"Informe o logradouro do {descricao}."
            )

        if not endereco["numero"]:
            raise ValueError(
                f"Informe o número do endereço do {descricao}."
            )

        if not endereco["bairro"]:
            raise ValueError(
                f"Informe o bairro do {descricao}."
            )

        if not endereco["cidade"]:
            raise ValueError(
                f"Informe a cidade do {descricao}."
            )

        if not endereco["uf"]:
            raise ValueError(
                f"Informe a UF do {descricao}."
            )

        if endereco["cep"]:
            cep_numeros = re.sub(
                r"\D",
                "",
                endereco["cep"]
            )

            if len(cep_numeros) != 8:
                raise ValueError(
                    f"O CEP do {descricao} deve ter 8 dígitos."
                )

    # =========================================================
    # PESSOAS DISTINTAS
    # =========================================================

    def validar_pessoas_distintas(
        self,
        condutor,
        proprietario,
        beneficiario,
        tipo_beneficiario
    ):
        cpf_condutor = self.normalizar_cpf(
            condutor["cpf"]
        )

        cpf_proprietario = self.normalizar_cpf(
            proprietario["cpf"]
        )

        cpf_beneficiario = self.normalizar_cpf(
            beneficiario["cpf"]
        )

        if (
            not self.condutor_proprietario_var.get()
            and cpf_condutor == cpf_proprietario
        ):
            raise ValueError(
                "Condutor e proprietário estão cadastrados "
                "como pessoas diferentes, mas possuem o mesmo CPF.\n\n"
                "Se forem a mesma pessoa, marque a opção "
                "\"O condutor também é o proprietário do veículo\"."
            )

        if tipo_beneficiario == "outro":

            if cpf_beneficiario == cpf_condutor:
                raise ValueError(
                    "O beneficiário foi informado como outra pessoa, "
                    "mas possui o mesmo CPF do condutor.\n\n"
                    "Se o condutor for o beneficiário, selecione "
                    "\"Condutor\"."
                )

            if cpf_beneficiario == cpf_proprietario:
                raise ValueError(
                    "O beneficiário foi informado como outra pessoa, "
                    "mas possui o mesmo CPF do proprietário.\n\n"
                    "Se o proprietário for o beneficiário, selecione "
                    "\"Proprietário\"."
                )

    # =========================================================
    # EMPRESA
    # =========================================================

    def obter_empresa(self):
        nome_escolhido = (
            self.empresa_var.get()
        )

        for empresa in EMPRESAS.values():
            if (
                empresa["nome_exibicao"]
                == nome_escolhido
            ):
                return empresa

        raise ValueError(
            "Selecione uma empresa válida."
        )

    # =========================================================
    # PLACA
    # =========================================================

    def placa_valida(self, placa):
        placa = (
            placa
            .upper()
            .replace("-", "")
            .replace(" ", "")
        )

        padrao_antigo = (
            r"^[A-Z]{3}[0-9]{4}$"
        )

        padrao_mercosul = (
            r"^[A-Z]{3}[0-9][A-Z][0-9]{2}$"
        )

        return bool(
            re.fullmatch(
                padrao_antigo,
                placa
            )
            or
            re.fullmatch(
                padrao_mercosul,
                placa
            )
        )

    # =========================================================
    # OCORRÊNCIA
    # =========================================================

    def validar_ocorrencia(self):
        texto_data = (
            self.data_ocorrencia
            .get()
            .strip()
        )

        if not texto_data:
            raise ValueError(
                "Informe a data da ocorrência no formato dd/mm/aaaa."
            )

        try:
            data_ocorrencia = datetime.strptime(
                texto_data,
                "%d/%m/%Y"
            ).date()

        except ValueError:
            raise ValueError(
                "Informe uma data de ocorrência válida "
                "no formato dd/mm/aaaa."
            )

        if data_ocorrencia > date.today():
            raise ValueError(
                "A data da ocorrência não pode estar no futuro."
            )

        texto_hora = (
            self.hora_ocorrencia
            .get()
            .strip()
        )

        if not texto_hora:
            raise ValueError(
                "Informe a hora da ocorrência no formato hh:mm."
            )

        try:
            datetime.strptime(
                texto_hora,
                "%H:%M"
            )

        except ValueError:
            raise ValueError(
                "Informe uma hora válida no formato hh:mm."
            )

        if not self.veiculo_modelo.get().strip():
            raise ValueError(
                "Informe o modelo do veículo particular."
            )

        placa_veiculo = (
            self.veiculo_placa
            .get()
            .strip()
        )

        if not placa_veiculo:
            raise ValueError(
                "Informe a placa do veículo particular."
            )

        if not self.placa_valida(
            placa_veiculo
        ):
            raise ValueError(
                "A placa do veículo particular não é válida.\n\n"
                "Use o padrão ABC1234 ou ABC1D23."
            )

        if not self.veiculo_chassi.get().strip():
            raise ValueError(
                "Informe o chassi do veículo particular."
            )

        if not self.veiculo_cor.get().strip():
            raise ValueError(
                "Informe a cor do veículo particular."
            )

        if not self.coletivo_numero.get().strip():
            raise ValueError(
                "Informe o número do coletivo."
            )

        placa_coletivo = (
            self.coletivo_placa
            .get()
            .strip()
        )

        if not placa_coletivo:
            raise ValueError(
                "Informe a placa do coletivo."
            )

        if not self.placa_valida(
            placa_coletivo
        ):
            raise ValueError(
                "A placa do coletivo não é válida.\n\n"
                "Use o padrão ABC1234 ou ABC1D23."
            )

        if not self.coletivo_chassi.get().strip():
            raise ValueError(
                "Informe o chassi do coletivo."
            )

    # =========================================================
    # VALOR
    # =========================================================

    def obter_valor(self):
        valor_texto = (
            self.valor
            .get()
            .strip()
            .replace("R$", "")
            .replace(" ", "")
        )

        if not valor_texto:
            raise ValueError(
                "Informe o valor do acordo."
            )

        try:
            valor = float(
                valor_texto
                .replace(".", "")
                .replace(",", ".")
            )

        except ValueError:
            raise ValueError(
                "Informe um valor válido.\n\n"
                "Exemplo: 1.500,00"
            )

        if valor <= 0:
            raise ValueError(
                "O valor do acordo deve ser maior que zero."
            )

        return valor

    # =========================================================
    # PAGAMENTO
    # =========================================================

    def validar_pagamento(self):
        forma = (
            self.forma_pagamento_var
            .get()
        )

        if forma == "pix":
            if not self.chave_pix.get().strip():
                raise ValueError(
                    "Informe a chave PIX utilizada para o pagamento."
                )

        else:
            if not self.banco.get().strip():
                raise ValueError(
                    "Informe o banco para a transferência."
                )

            if not self.agencia.get().strip():
                raise ValueError(
                    "Informe a agência para a transferência."
                )

            if not self.conta.get().strip():
                raise ValueError(
                    "Informe a conta para a transferência."
                )

    # =========================================================
    # GERAÇÃO
    # =========================================================

    def gerar(self):
        try:
            empresa = self.obter_empresa()

            condutor = self.obter_pessoa(
                self.condutor
            )

            self.validar_pessoa(
                condutor,
                "condutor"
            )

            if self.condutor_proprietario_var.get():
                proprietario = condutor

            else:
                proprietario = self.obter_pessoa(
                    self.proprietario
                )

                self.validar_pessoa(
                    proprietario,
                    "proprietário"
                )

            tipo_beneficiario = (
                self.beneficiario_tipo_var
                .get()
            )

            if tipo_beneficiario == "condutor":
                beneficiario = condutor

            elif tipo_beneficiario == "proprietario":
                beneficiario = proprietario

            else:
                beneficiario = self.obter_pessoa(
                    self.outro_beneficiario
                )

                self.validar_pessoa(
                    beneficiario,
                    "beneficiário"
                )

            self.validar_pessoas_distintas(
                condutor=condutor,
                proprietario=proprietario,
                beneficiario=beneficiario,
                tipo_beneficiario=tipo_beneficiario
            )

            self.validar_ocorrencia()

            ocorrencia = criar_ocorrencia(
                data=self.data_ocorrencia.get().strip(),
                hora=self.hora_ocorrencia.get().strip(),

                veiculo_modelo=self.veiculo_modelo.get().strip(),
                veiculo_placa=self.veiculo_placa.get().strip(),
                veiculo_chassi=self.veiculo_chassi.get().strip(),
                veiculo_cor=self.veiculo_cor.get().strip(),

                coletivo_numero=self.coletivo_numero.get().strip(),
                coletivo_placa=self.coletivo_placa.get().strip(),
                coletivo_chassi=self.coletivo_chassi.get().strip(),

                descricao=self.descricao_ocorrencia.get().strip()
            )

            valor = self.obter_valor()

            self.validar_pagamento()

            forma = (
                self.forma_pagamento_var
                .get()
            )

            pagamento = criar_pagamento(
                valor=valor,
                forma=forma,
                beneficiario=beneficiario,

                chave_pix=(
                    self.chave_pix.get().strip()
                    if forma == "pix"
                    else ""
                ),

                banco=(
                    self.banco.get().strip()
                    if forma != "pix"
                    else ""
                ),

                agencia=(
                    self.agencia.get().strip()
                    if forma != "pix"
                    else ""
                ),

                conta=(
                    self.conta.get().strip()
                    if forma != "pix"
                    else ""
                )
            )

            termo = criar_termo(
                empresa=empresa,
                condutor=condutor,
                proprietario=proprietario,
                beneficiario=beneficiario,
                ocorrencia=ocorrencia,
                pagamento=pagamento,
                data_termo=self.data_termo.get()
            )

            formato = (
                self.formato_saida_var
                .get()
            )

            if formato == "pdf":
                extensao = ".pdf"
                tipos_arquivo = [
                    (
                        "Documento PDF",
                        "*.pdf"
                    )
                ]
                titulo_salvar = "Salvar termo em PDF"

            else:
                extensao = ".docx"
                tipos_arquivo = [
                    (
                        "Documento do Word",
                        "*.docx"
                    )
                ]

                if formato == "ambos":
                    titulo_salvar = "Salvar termo em Word e PDF"
                else:
                    titulo_salvar = "Salvar termo em Word"

            nome_sugerido = sugerir_nome_arquivo(
                termo,
                extensao=extensao
            )

            caminho_saida = filedialog.asksaveasfilename(
                parent=self.root,
                title=titulo_salvar,
                defaultextension=extensao,
                filetypes=tipos_arquivo,
                initialfile=nome_sugerido
            )

            if not caminho_saida:
                return

            arquivos = gerar_saida(
                termo,
                caminho_saida,
                formato
            )

            caminhos_gerados = []

            if arquivos["word"]:
                caminhos_gerados.append(
                    f"Word: {arquivos['word']}"
                )

            if arquivos["pdf"]:
                caminhos_gerados.append(
                    f"PDF: {arquivos['pdf']}"
                )

            texto_arquivos = "\n".join(
                caminhos_gerados
            )

            messagebox.showinfo(
                "Termo gerado com sucesso",
                (
                    "O documento foi salvo com sucesso.\n\n"
                    f"{texto_arquivos}"
                ),
                parent=self.root
            )

            # Abre o Word quando ele fizer parte da saída.
            if arquivos["word"]:
                self.abrir_documento(
                    arquivos["word"]
                )

            # Quando a saída for somente PDF,
            # abre o próprio PDF.
            elif arquivos["pdf"]:
                self.abrir_documento(
                    arquivos["pdf"]
                )

        except ValueError as erro:
            messagebox.showerror(
                "Verifique os dados",
                str(erro),
                parent=self.root
            )

        except FileNotFoundError as erro:
            messagebox.showerror(
                "Modelo do termo não encontrado",
                (
                    "Não foi possível localizar o modelo do Word "
                    "necessário para gerar este termo.\n\n"
                    f"Detalhes: {erro}"
                ),
                parent=self.root
            )

        except PermissionError:
            messagebox.showerror(
                "Não foi possível salvar o documento",
                (
                    "O arquivo não pôde ser salvo.\n\n"
                    "Verifique se já existe um documento com esse nome "
                    "aberto no Word ou se você possui permissão para "
                    "salvar na pasta escolhida."
                ),
                parent=self.root
            )

        except Exception as erro:
            messagebox.showerror(
                "Não foi possível gerar o termo",
                (
                    "Ocorreu um problema inesperado durante a geração "
                    "do documento.\n\n"
                    f"Detalhes: {erro}"
                ),
                parent=self.root
            )

    # =========================================================
    # ABRIR DOCUMENTO
    # =========================================================

    def abrir_documento(self, caminho):
        caminho = Path(
            caminho
        ).resolve()

        if os.name == "nt":
            os.startfile(
                caminho
            )
