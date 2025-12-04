from fpdf import FPDF
import pandas as pd
import os

class PDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 12)
        self.cell(0, 10, 'Orçamento de Produtos', 0, 1, 'C')
        self.ln(10)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Página {self.page_no()}', 0, 0, 'C')

def gerar_pdf_orcamento(cliente_info, itens_orcamento):
    pdf = PDF()
    pdf.add_page()
    
    # Informações do Cliente
    pdf.set_font('Arial', 'B', 10)
    pdf.cell(0, 10, f"Cliente: {cliente_info['nome']}", 0, 1)
    pdf.set_font('Arial', '', 10)
    pdf.cell(0, 5, f"Empresa: {cliente_info['empresa']}", 0, 1)
    pdf.cell(0, 5, f"Email: {cliente_info['email']}", 0, 1)
    pdf.cell(0, 5, f"Telefone: {cliente_info['telefone']}", 0, 1)
    pdf.ln(10)
    
    # Tabela de Itens
    pdf.set_font('Arial', 'B', 10)
    pdf.cell(60, 10, 'Produto', 1)
    pdf.cell(40, 10, 'Modelo', 1)
    pdf.cell(20, 10, 'Qtd', 1, 0, 'C')
    pdf.cell(30, 10, 'Preço Unit.', 1, 0, 'R')
    pdf.cell(30, 10, 'Total', 1, 0, 'R')
    pdf.ln()
    
    pdf.set_font('Arial', '', 10)
    total_geral = 0
    
    for item in itens_orcamento:
        nome_produto = item['produto']
        modelo = item['modelo']
        qtd = item['quantidade']
        preco = item['preco_base']
        total_item = qtd * preco
        total_geral += total_item
        
        pdf.cell(60, 10, str(nome_produto)[:25], 1)
        pdf.cell(40, 10, str(modelo)[:15], 1)
        pdf.cell(20, 10, str(qtd), 1, 0, 'C')
        pdf.cell(30, 10, f"R$ {preco:.2f}", 1, 0, 'R')
        pdf.cell(30, 10, f"R$ {total_item:.2f}", 1, 0, 'R')
        pdf.ln()
        
    pdf.ln(5)
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 10, f"Total Geral: R$ {total_geral:.2f}", 0, 1, 'R')
    
    filename = f"orcamento_{cliente_info['nome'].replace(' ', '_')}.pdf"
    pdf.output(filename)
    return filename
