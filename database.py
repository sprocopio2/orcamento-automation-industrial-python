import sqlite3
import pandas as pd

DB_FILE = "sistema_orcamentos.db"

def init_db():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    
    # Tabela de Clientes
    c.execute('''CREATE TABLE IF NOT EXISTS clientes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nome TEXT NOT NULL,
                    empresa TEXT,
                    email TEXT,
                    telefone TEXT
                )''')
    
    # Tabela de Produtos (Simulando o que virá do PDF)
    c.execute('''CREATE TABLE IF NOT EXISTS produtos (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    produto TEXT NOT NULL,
                    fabricante TEXT,
                    modelo TEXT,
                    numero_serie TEXT,
                    opcionais TEXT,
                    preco_base REAL
                )''')
                
    # Tabela de Orçamentos (Cabeçalho)
    c.execute('''CREATE TABLE IF NOT EXISTS orcamentos (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    cliente_id INTEGER,
                    data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (cliente_id) REFERENCES clientes (id)
                )''')

    # Tabela de Itens do Orçamento
    c.execute('''CREATE TABLE IF NOT EXISTS orcamento_itens (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    orcamento_id INTEGER,
                    produto_id INTEGER,
                    quantidade INTEGER,
                    FOREIGN KEY (orcamento_id) REFERENCES orcamentos (id),
                    FOREIGN KEY (produto_id) REFERENCES produtos (id)
                )''')
    
    conn.commit()
    conn.close()

def add_cliente(nome, empresa, email, telefone):
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("INSERT INTO clientes (nome, empresa, email, telefone) VALUES (?, ?, ?, ?)",
              (nome, empresa, email, telefone))
    conn.commit()
    conn.close()

def get_clientes():
    conn = sqlite3.connect(DB_FILE)
    df = pd.read_sql_query("SELECT * FROM clientes", conn)
    conn.close()
    return df

def add_produto_mock(produto, fabricante, modelo, numero_serie, opcionais, preco_base):
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("INSERT INTO produtos (produto, fabricante, modelo, numero_serie, opcionais, preco_base) VALUES (?, ?, ?, ?, ?, ?)",
              (produto, fabricante, modelo, numero_serie, opcionais, preco_base))
    conn.commit()
    conn.close()

def get_produtos():
    conn = sqlite3.connect(DB_FILE)
    df = pd.read_sql_query("SELECT * FROM produtos", conn)
    conn.close()
    return df
