# Sistema de Gestão Comercial (C&P)

Este é um aplicativo desktop moderno para gestão de clientes, produtos, pedidos e relatórios comerciais. O sistema foi desenvolvido em **Python** utilizando a biblioteca **CustomTkinter** para uma interface gráfica escura, elegante e responsiva, com persistência de dados em **SQLite**.

---

## 🚀 Funcionalidades Principais

*   **Gestão de Clientes (CRUD)**: Cadastro, edição, visualização e exclusão de clientes.
*   **Gestão de Produtos (CRUD)**: Cadastro, controle de preços, estoque e exclusão de itens.
*   **Gestão de Pedidos**:
    *   Carrinho de compras interativo com validação automática de estoque.
    *   Criação de pedidos vinculados a clientes.
    *   Atualização de status do pedido (*aberto, em andamento, concluído, cancelado*).
    *   Exclusão lógica de pedidos com cascata de itens do pedido.
*   **Dashboard de Relatórios**:
    *   Indicadores de faturamento total acumulado e volume de pedidos concluídos.
    *   Ranking dos produtos mais vendidos ordenados por quantidade e receita.
*   **Exportação de PDF**: Exportação profissional dos dados de relatórios com gráficos simulados em tabelas e formatação amigável para impressão.
*   **Banco de Dados Inteligente**: Inicialização automática das tabelas e arquivos do banco de dados na primeira execução da aplicação.

---

## 🛠️ Tecnologias Utilizadas

*   **Linguagem**: Python 3.x
*   **Interface Gráfica**: [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter) (Interface moderna baseada no Tkinter)
*   **Banco de Dados**: SQLite (nativo do Python, com suporte a chaves estrangeiras)
*   **Gerador de PDFs**: [fpdf2](https://github.com/py-pdf/fpdf2)

---

## 📦 Instalação e Configuração

Para executar o projeto em sua máquina local, certifique-se de ter o Python 3 instalado e siga os passos abaixo:

### 1. Criar um Ambiente Virtual (venv)
Crie um ambiente isolado para instalar as dependências do projeto:
```bash
python3 -m venv venv
```

### 2. Ativar o Ambiente Virtual
*   No **Linux/macOS**:
    ```bash
    source venv/bin/activate
    ```
*   No **Windows** (PowerShell):
    ```cmd
    .\venv\Scripts\Activate.ps1
    ```

### 3. Instalar as Dependências
Com o ambiente virtual ativo, instale as bibliotecas necessárias:
```bash
pip install -r requirements.txt
```

---

## 🖥️ Como Executar a Aplicação

Para iniciar o sistema de gestão, basta executar o script principal com o ambiente virtual ativo:
```bash
python main.py
```
> **Nota:** Se o arquivo `banco.db` não estiver presente na pasta `database`, o aplicativo irá gerá-lo e configurar todas as tabelas e relacionamentos automaticamente na primeira inicialização.

---

## 🧪 Como Rodar os Testes Automatizados

O sistema conta com testes de integração e unitários para validar a lógica de banco de dados e modelos (CRUDs e baixa de estoque). Para executá-los, use o comando:
```bash
python -m unittest tests/test_models.py
```

---

## 📁 Estrutura de Diretórios do Projeto

```text
├── database/            # Arquivos do banco de dados e conexões
│   ├── banco.db         # Banco de dados SQLite (criado automaticamente)
│   ├── conexao.py       # Gerenciador de conexão e inicializador do banco
│   └── schema.sql       # Script de criação das tabelas do banco
├── gui/                 # Telas da Interface Gráfica (CustomTkinter)
│   ├── janela_principal.py # Container e menu lateral do app
│   ├── tela_clientes.py # Tela de gestão de clientes
│   ├── tela_pedidos.py  # Tela de vendas e carrinho de compras
│   ├── tela_produtos.py # Tela de gestão de produtos
│   ├── tela_relatorios.py # Painel de estatísticas e exportação
│   └── tema.py          # Design system (paleta de cores e fontes)
├── models/              # Lógica de negócio e CRUD de banco de dados
│   ├── cliente.py       # CRUD de clientes
│   ├── pedido.py        # Criação, listagem e alteração de pedidos/itens
│   └── produto.py       # CRUD de produtos e baixa de estoque
├── relatorios/          # Motor de geração de PDFs
│   └── gerador_pdf.py   # Lógica do gerador de relatórios fpdf2
├── tests/               # Testes automatizados do sistema
│   └── test_models.py   # Suíte de testes unitários dos modelos
├── main.py              # Ponto de entrada do aplicativo
├── requirements.txt     # Arquivo com as dependências do projeto
└── README.md            # Documentação oficial do projeto (este arquivo)
```
