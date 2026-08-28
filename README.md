# 📄 Gerador de Termos

Aplicação desktop desenvolvida em **Python** para automatizar a criação de **Termos de Transação/Acordo**, utilizando modelos padronizados em Word.

O sistema recebe os dados das partes envolvidas, da ocorrência, dos veículos e do pagamento e monta automaticamente o documento adequado, reduzindo o preenchimento manual e a possibilidade de erros.

> **Versão atual:** `v1.0.0`

---

## ✨ Funcionalidades

### 👥 Partes envolvidas

- Cadastro do condutor.
- Cadastro do proprietário do veículo.
- Identificação quando condutor e proprietário são a mesma pessoa.
- Definição do beneficiário do pagamento.
- Suporte automático a termos com **2, 3 ou 4 transigentes**.
- Identificação das pessoas pelo CPF para evitar duplicidades.
- Adequação automática de gênero na redação do documento.
- RG opcional.
- Endereço estruturado e formatado automaticamente.

### 🚗 Ocorrência

- Data e horário da ocorrência.
- Situação do condutor.
- Dados do veículo particular:
  - modelo;
  - placa;
  - chassi;
  - cor.
- Dados do coletivo:
  - número;
  - placa;
  - chassi.

### 💰 Pagamento

Suporte a:

- PIX;
- transferência bancária.

O sistema também realiza automaticamente:

- formatação do valor em reais;
- conversão do valor para extenso;
- identificação do transigente proprietário da conta ou chave utilizada no pagamento.

### 📄 Geração do documento

O usuário pode escolher entre:

- **Word (`.docx`)**
- **PDF (`.pdf`)**
- **Word + PDF**

Também é possível escolher onde o documento será salvo.

Após a geração, o arquivo é aberto automaticamente.

---

## 🏢 Empresas e modelos

O sistema possui modelos específicos para:

- **ANSAL Matriz**
- **ANSAL Filial**
- **Viação São Francisco (VSFL)**

Para cada empresa existem modelos próprios para documentos com:

| Quantidade | Estrutura |
|---|---|
| 2 transigentes | Empresa + Condutor |
| 3 transigentes | Empresa + duas pessoas |
| 4 transigentes | Empresa + três pessoas |

A escolha do modelo é feita automaticamente pelo sistema.

---

## 🔎 Regras dos transigentes

A empresa responsável pelo termo é sempre a **Primeira Transigente**.

A partir dela, o sistema determina automaticamente a posição das demais pessoas:

**Segundo Transigente** → Condutor

**Terceiro Transigente** → Proprietário, quando diferente do condutor

**Terceiro ou Quarto Transigente** → Beneficiário, quando for uma pessoa diferente das anteriores

A comparação é realizada pelo **CPF**, evitando que a mesma pessoa seja cadastrada duas vezes no documento.

O sistema também adapta automaticamente expressões como:

- SEGUNDO / SEGUNDA;
- TERCEIRO / TERCEIRA;
- QUARTO / QUARTA;
- inscrito / inscrita;
- domiciliado / domiciliada;
- do / da.

---

## ✅ Validações

Antes da geração do termo, o sistema verifica os principais dados informados, incluindo:

- CPF;
- CPF duplicado entre pessoas distintas;
- campos obrigatórios;
- endereço;
- CEP;
- data da ocorrência;
- horário;
- placa do veículo;
- placa do coletivo;
- valor do acordo;
- dados necessários para PIX ou transferência bancária.

As mensagens apresentadas ao usuário indicam o campo ou problema que precisa ser corrigido.

---

## 🖥️ Interface

A aplicação possui interface gráfica desenvolvida com **Tkinter**.

Entre os recursos disponíveis estão:

- formulário único para montagem do termo;
- campos exibidos ou ocultados conforme as escolhas do usuário;
- escolha do formato do documento;
- seleção do local de salvamento;
- botão **Limpar formulário**;
- confirmação antes de apagar os dados preenchidos;
- mensagens de validação, erro e sucesso.

---

## 🛠️ Tecnologias utilizadas

- **Python**
- **Tkinter**
- **docxtpl**
- **python-docx**
- **num2words**
- **pywin32**
- **PyInstaller**
- **Git / GitHub**

---

## 📁 Estrutura do projeto

```text
Gerador_Termos/
│
├── assets/
│   └── gerador_termos.ico
│
├── modelos/
│   ├── ansal_matriz_2.docx
│   ├── ansal_matriz_3.docx
│   ├── ansal_matriz_4.docx
│   ├── ansal_filial_2.docx
│   ├── ansal_filial_3.docx
│   ├── ansal_filial_4.docx
│   ├── vsfl_2.docx
│   ├── vsfl_3.docx
│   └── vsfl_4.docx
│
├── dados.py
├── empresas.py
├── formatadores.py
├── gerador.py
├── interface.py
├── interface_teste.py
├── main.py
├── regras.py
├── termo.py
├── requirements.txt
└── README.md
```

---

## 🚀 Executando o projeto

> Esta seção serve como documentação para recriar o ambiente de desenvolvimento no futuro.

### 1. Criar o ambiente virtual

```powershell
python -m venv .venv
```

### 2. Ativar o ambiente

No PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Instalar as dependências

```powershell
pip install -r requirements.txt
```

### 4. Executar a aplicação

```powershell
python main.py
```

Para executar a versão utilizada durante o desenvolvimento e os testes:

```powershell
python interface_teste.py
```

---

## 📦 Gerando o executável

A aplicação pode ser distribuída como um único arquivo `.exe` utilizando o **PyInstaller**.

```powershell
pyinstaller --noconfirm --clean --onefile --windowed --name Gerador_Termos --icon "assets\gerador_termos.ico" --add-data "modelos;modelos" --add-data "assets;assets" --hidden-import win32com.client main.py
```

Após a compilação, o executável será criado em:

```text
dist/
└── Gerador_Termos.exe
```

O usuário final não precisa executar o projeto pelo Python.

---

## 📑 Geração de PDF

Para preservar a formatação dos documentos oficiais, o PDF não é reconstruído separadamente.

O fluxo utilizado é:

```text
Modelo Word
    ↓
Documento preenchido
    ↓
Microsoft Word
    ↓
PDF
```

Por isso, a geração em PDF requer o **Microsoft Word instalado no computador**.

A geração somente em Word não depende dessa conversão.

---

## 🧪 Testes

A versão `v1.0.0` foi validada com diferentes composições de partes:

- 2 transigentes;
- 3 transigentes;
- 4 transigentes;
- condutor também proprietário;
- proprietário diferente do condutor;
- beneficiário sendo condutor;
- beneficiário sendo proprietário;
- beneficiário sendo uma terceira pessoa;
- geração em Word;
- geração em PDF;
- geração simultânea em Word + PDF;
- execução da aplicação através do `.exe`.

---

## 🏷️ Versão

### v1.0.0

Primeira versão estável do **Gerador de Termos**.

A partir desta versão, novos casos encontrados durante o uso real poderão ser tratados em atualizações posteriores.

---

> 📄 **Gerador de Termos** — automação do preenchimento e geração de Termos de Transação/Acordo.