# Sistema de Orçamentos Industrial

## Arquitetura da Aplicação

A aplicação é composta pelos seguintes módulos principais:

1. **`main.py`**: Interface principal da aplicação, construída com Streamlit. Permite gerenciar clientes, produtos e criar orçamentos.
2. **`database.py`**: Gerencia o banco de dados SQLite, incluindo tabelas para clientes, produtos e orçamentos.
3. **`pdf_generator.py`**: Responsável por gerar PDFs dos orçamentos criados.
4. **`inspect_pdf.py`**: Script para extrair informações de produtos de um arquivo PDF e inseri-las no banco de dados.
5. **`requirements.txt`**: Lista de dependências necessárias para rodar a aplicação.

## Passo a Passo para Instalação e Configuração

### Pré-requisitos
- Python 3.8 ou superior instalado.
- Gerenciador de pacotes `pip`.

### 1. Clonar o Repositório
Faça o download ou clone o repositório para sua máquina local:
```bash
# Substitua pelo comando correto se estiver usando HTTPS ou SSH
git clone <URL_DO_REPOSITORIO>
cd Automação Industrial
```

### 2. Criar e Ativar um Ambiente Virtual
Crie um ambiente virtual para isolar as dependências da aplicação:
```bash
python -m venv .venv
# Ativar o ambiente virtual no Windows
.venv\Scripts\activate
```

### 3. Instalar Dependências
Instale as bibliotecas necessárias listadas no arquivo `requirements.txt`:
```bash
pip install -r requirements.txt
```

### 4. Configurar o Banco de Dados
O banco de dados será configurado automaticamente ao iniciar a aplicação pela primeira vez. Certifique-se de que o arquivo `database.py` está presente.

### 5. Executar a Aplicação
Inicie a aplicação com o comando:
```bash
streamlit run main.py
```
Acesse a interface no navegador pelo endereço `http://localhost:8501`.

### 6. Extrair Produtos de um PDF
Para extrair produtos de um arquivo PDF e adicioná-los ao banco de dados:
```bash
python inspect_pdf.py
```
Certifique-se de que o arquivo PDF está no diretório raiz e o caminho está configurado corretamente no script `inspect_pdf.py`.

## Funcionalidades
- **Cadastro de Clientes**: Adicione e visualize clientes.
- **Catálogo de Produtos**: Gerencie produtos e importe informações de PDFs.
- **Criação de Orçamentos**: Selecione clientes e produtos para gerar orçamentos em PDF.

## Estrutura de Diretórios
```
Automação Industrial/
├── database.py
├── inspect_pdf.py
├── main.py
├── pdf_generator.py
├── requirements.txt
└── sistema_orcamentos.db  # Gerado automaticamente
```

## Suporte
Se encontrar problemas, entre em contato com o desenvolvedor ou abra uma issue no repositório.