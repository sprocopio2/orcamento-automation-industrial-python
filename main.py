import streamlit as st
import pandas as pd
import database as db
from pdf_generator import gerar_pdf_orcamento
import os

# Configuração da Página
st.set_page_config(page_title="Sistema de Orçamentos", layout="wide")

# Inicializar Banco de Dados
if 'db_initialized' not in st.session_state:
    db.init_db()
    # Adicionar alguns produtos de exemplo se estiver vazio
    if db.get_produtos().empty:
        db.add_produto_mock("Sensor Indutivo", "SICK", "IME12", "SN123456", "Cabo 2m", 150.00)
        db.add_produto_mock("CLP Compacto", "Siemens", "S7-1200", "SN987654", "Fonte 24V", 1200.00)
        db.add_produto_mock("Inversor de Frequência", "WEG", "CFW500", "SN555555", "IHM Remota", 850.00)
    st.session_state['db_initialized'] = True

st.title("🏭 Sistema de Orçamentos Industrial")

# Menu Lateral
menu = st.sidebar.selectbox("Menu", ["Novo Orçamento", "Cadastro de Clientes", "Catálogo de Produtos"])

if menu == "Cadastro de Clientes":
    st.header("👤 Cadastro de Clientes")
    with st.form("form_cliente"):
        nome = st.text_input("Nome do Cliente")
        empresa = st.text_input("Empresa")
        email = st.text_input("Email")
        telefone = st.text_input("Telefone")
        submitted = st.form_submit_button("Cadastrar")
        
        if submitted:
            if nome:
                db.add_cliente(nome, empresa, email, telefone)
                st.success(f"Cliente {nome} cadastrado com sucesso!")
            else:
                st.error("O nome é obrigatório.")
    
    st.subheader("Clientes Cadastrados")
    df_clientes = db.get_clientes()
    st.dataframe(df_clientes)

elif menu == "Catálogo de Produtos":
    st.header("📦 Catálogo de Produtos")
    st.info("Aqui futuramente faremos a importação do PDF.")
    
    # Upload de PDF (Placeholder para funcionalidade futura)
    uploaded_file = st.file_uploader("Carregar Catálogo PDF (Extração em Breve)", type="pdf")
    if uploaded_file:
        st.write("Arquivo recebido. A lógica de extração será implementada aqui.")
        
    df_produtos = db.get_produtos()
    st.dataframe(df_produtos)

elif menu == "Novo Orçamento":
    st.header("📝 Criar Novo Orçamento")
    
    # Seleção de Cliente
    df_clientes = db.get_clientes()
    if df_clientes.empty:
        st.warning("Cadastre um cliente primeiro.")
    else:
        cliente_options = df_clientes['nome'].tolist()
        selected_cliente_nome = st.selectbox("Selecione o Cliente", cliente_options)
        
        # Recuperar dados completos do cliente selecionado
        cliente_data = df_clientes[df_clientes['nome'] == selected_cliente_nome].iloc[0]
        
        st.divider()
        
        # Seleção de Produtos
        st.subheader("Adicionar Produtos")
        df_produtos = db.get_produtos()
        
        if 'orcamento_itens' not in st.session_state:
            st.session_state.orcamento_itens = []
            
        col1, col2, col3 = st.columns([3, 1, 1])
        with col1:
            produtos_selecionados = st.multiselect("Produtos", df_produtos['produto'] + " - " + df_produtos['modelo'])
        with col2:
            quantidade = st.number_input("Quantidade", min_value=1, value=1)
        with col3:
            add_btn = st.button("Adicionar Itens")
            
        if add_btn:
            for produto_selecionado in produtos_selecionados:
                prod_nome = produto_selecionado.split(" - ")[0]
                prod_modelo = produto_selecionado.split(" - ")[1]
                prod_data = df_produtos[(df_produtos['produto'] == prod_nome) & (df_produtos['modelo'] == prod_modelo)].iloc[0]
                
                item = {
                    'produto': prod_data['produto'],
                    'modelo': prod_data['modelo'],
                    'quantidade': quantidade,
                    'preco_base': prod_data['preco_base']
                }
                st.session_state.orcamento_itens.append(item)
            st.success("Itens adicionados!")

        # Visualizar Itens do Orçamento Atual
        if st.session_state.orcamento_itens:
            st.write("### Itens do Orçamento")
            df_itens = pd.DataFrame(st.session_state.orcamento_itens)
            df_itens['Total'] = df_itens['quantidade'] * df_itens['preco_base']
            st.dataframe(df_itens)
            
            total_orcamento = df_itens['Total'].sum()
            st.write(f"### Total: R$ {total_orcamento:.2f}")
            
            if st.button("Gerar PDF do Orçamento"):
                filename = gerar_pdf_orcamento(cliente_data, st.session_state.orcamento_itens)
                
                with open(filename, "rb") as pdf_file:
                    PDFbyte = pdf_file.read()
                    
                st.download_button(label="📥 Baixar PDF",
                                   data=PDFbyte,
                                   file_name=filename,
                                   mime='application/octet-stream')
                st.success("PDF Gerado com sucesso!")
