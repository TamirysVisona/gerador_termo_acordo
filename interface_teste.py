import tkinter as tk
from tkinter import ttk, messagebox

from interface import GeradorTermosApp


class GeradorTermosAppTeste(GeradorTermosApp):
    """
    Versão de desenvolvimento da interface.

    Reaproveita toda a interface oficial de `interface.py` e adiciona
    somente as ferramentas de preenchimento automático para testes.
    """

    def criar_interface(self):
        # Cria primeiro toda a interface oficial.
        super().criar_interface()

        # Abre uma linha logo abaixo do título para inserir
        # exclusivamente as ferramentas de teste.
        self.deslocar_interface_para_teste()

        # Cria o painel de desenvolvimento.
        self.criar_area_teste()

    # =========================================================
    # ÁREA DE TESTE
    # =========================================================

    def deslocar_interface_para_teste(self):
        """
        Move os blocos principais da interface uma linha para baixo,
        preservando a interface oficial sem qualquer código de teste.
        """
        for widget in self.container.grid_slaves():
            info = widget.grid_info()

            if "row" not in info:
                continue

            linha = int(info["row"])

            # Mantém o título na linha 0.
            # Tudo que estiver abaixo dele desce uma linha.
            if linha >= 1:
                widget.grid_configure(
                    row=linha + 1
                )

    def criar_area_teste(self):
        frame_teste = ttk.LabelFrame(
            self.container,
            text="Modo de teste",
            padding=8
        )

        frame_teste.grid(
            row=1,
            column=0,
            columnspan=2,
            sticky="ew",
            padx=5,
            pady=(0, 8)
        )

        ttk.Label(
            frame_teste,
            text="Cenário:"
        ).grid(
            row=0,
            column=0,
            padx=8,
            pady=5,
            sticky="w"
        )

        self.cenario_teste_var = tk.StringVar(
            value="4 transigentes"
        )

        self.combo_cenario_teste = ttk.Combobox(
            frame_teste,
            textvariable=self.cenario_teste_var,
            values=[
                "2 transigentes",
                "3 transigentes",
                "4 transigentes"
            ],
            state="readonly",
            width=20
        )

        self.combo_cenario_teste.grid(
            row=0,
            column=1,
            padx=8,
            pady=5,
            sticky="w"
        )

        ttk.Button(
            frame_teste,
            text="Preencher teste",
            command=self.preencher_teste
        ).grid(
            row=0,
            column=2,
            padx=8,
            pady=5
        )

    # =========================================================
    # FUNÇÕES AUXILIARES DE TESTE
    # =========================================================

    def definir_entry(self, entry, valor):
        entry.delete(
            0,
            tk.END
        )

        entry.insert(
            0,
            valor
        )

    def preencher_pessoa(
        self,
        campos,
        nome,
        cpf,
        genero,
        logradouro,
        numero,
        bairro,
        cidade,
        uf,
        cep,
        rg="",
        complemento=""
    ):
        self.definir_entry(
            campos["nome"],
            nome
        )

        self.definir_entry(
            campos["cpf"],
            cpf
        )

        self.definir_entry(
            campos["rg"],
            rg
        )

        campos["genero"].set(
            genero
        )

        self.definir_entry(
            campos["logradouro"],
            logradouro
        )

        self.definir_entry(
            campos["numero"],
            numero
        )

        self.definir_entry(
            campos["complemento"],
            complemento
        )

        self.definir_entry(
            campos["bairro"],
            bairro
        )

        self.definir_entry(
            campos["cidade"],
            cidade
        )

        campos["uf"].set(
            uf
        )

        self.definir_entry(
            campos["cep"],
            cep
        )

    # =========================================================
    # PREENCHIMENTO AUTOMÁTICO
    # =========================================================

    def preencher_teste(self):
        cenario = self.cenario_teste_var.get()

        # -----------------------------------------------------
        # CONDUTOR
        # -----------------------------------------------------

        self.preencher_pessoa(
            self.condutor,
            nome="João da Silva",
            cpf="123.456.789-09",
            rg="",
            genero="Masculino",
            logradouro="Rua das Flores",
            numero="10",
            complemento="",
            bairro="Esmeralda",
            cidade="Juiz de Fora",
            uf="MG",
            cep="36047-123"
        )

        # -----------------------------------------------------
        # PROPRIETÁRIO
        # -----------------------------------------------------

        self.preencher_pessoa(
            self.proprietario,
            nome="Maria da Graça",
            cpf="987.654.321-00",
            rg="MG-12345678",
            genero="Feminino",
            logradouro="Rua das Magnólias",
            numero="100",
            complemento="Casa 1",
            bairro="Grama",
            cidade="Juiz de Fora",
            uf="MG",
            cep="36048-321"
        )

        # -----------------------------------------------------
        # OUTRO BENEFICIÁRIO
        # -----------------------------------------------------

        self.preencher_pessoa(
            self.outro_beneficiario,
            nome="Francisca de Souza",
            cpf="246.813.579-28",
            rg="",
            genero="Feminino",
            logradouro="Rua das Rosas",
            numero="55",
            complemento="Apartamento 402",
            bairro="Linhares",
            cidade="Juiz de Fora",
            uf="MG",
            cep="36060-123"
        )

        # -----------------------------------------------------
        # CENÁRIO
        # -----------------------------------------------------

        if cenario == "2 transigentes":
            self.condutor_proprietario_var.set(
                True
            )

            self.beneficiario_tipo_var.set(
                "condutor"
            )

        elif cenario == "3 transigentes":
            self.condutor_proprietario_var.set(
                False
            )

            self.beneficiario_tipo_var.set(
                "proprietario"
            )

        else:
            self.condutor_proprietario_var.set(
                False
            )

            self.beneficiario_tipo_var.set(
                "outro"
            )

        self.atualizar_proprietario()
        self.atualizar_beneficiario()

        # -----------------------------------------------------
        # OCORRÊNCIA
        # -----------------------------------------------------

        self.definir_entry(
            self.data_ocorrencia,
            "15/08/2026"
        )

        self.definir_entry(
            self.hora_ocorrencia,
            "18:00"
        )

        self.descricao_ocorrencia.set(
            "conduzia"
        )

        # -----------------------------------------------------
        # VEÍCULO PARTICULAR
        # -----------------------------------------------------

        self.definir_entry(
            self.veiculo_modelo,
            "Corsa"
        )

        self.definir_entry(
            self.veiculo_placa,
            "ABC1D23"
        )

        self.definir_entry(
            self.veiculo_chassi,
            "9BWZZZ377VT004251"
        )

        self.definir_entry(
            self.veiculo_cor,
            "Preta"
        )

        # -----------------------------------------------------
        # COLETIVO
        # -----------------------------------------------------

        self.definir_entry(
            self.coletivo_numero,
            "456"
        )

        self.definir_entry(
            self.coletivo_placa,
            "DEF5678"
        )

        self.definir_entry(
            self.coletivo_chassi,
            "9BWZZZ377VT004999"
        )

        # -----------------------------------------------------
        # PAGAMENTO
        # -----------------------------------------------------

        self.definir_entry(
            self.valor,
            "1.500,00"
        )

        self.forma_pagamento_var.set(
            "transferencia"
        )

        self.atualizar_pagamento()

        self.definir_entry(
            self.banco,
            "Banco Teste"
        )

        self.definir_entry(
            self.agencia,
            "1234"
        )

        self.definir_entry(
            self.conta,
            "56789-0"
        )

        # Deixa uma chave PIX preparada para quando quisermos
        # trocar manualmente a forma de pagamento durante o teste.
        self.definir_entry(
            self.chave_pix,
            "12345678909"
        )

        messagebox.showinfo(
            "Dados de teste",
            (
                f'Cenário "{cenario}" preenchido.\n\n'
                "Agora é só clicar em Gerar Termo."
            )
        )


def main():
    root = tk.Tk()

    GeradorTermosAppTeste(
        root
    )

    root.mainloop()


if __name__ == "__main__":
    main()
