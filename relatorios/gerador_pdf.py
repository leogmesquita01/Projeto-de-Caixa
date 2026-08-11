import datetime
from fpdf import FPDF

def limpar_texto(texto):
    """
    Sanitiza o texto para garantir compatibilidade com a codificação Latin-1 (padrão das fontes core do FPDF).
    Substitui aspas inteligentes e traços especiais por caracteres normais e filtra caracteres incompatíveis.
    """
    if not isinstance(texto, str):
        return str(texto)
        
    substituicoes = {
        "\u2013": "-",
        "\u2014": "-",
        "\u201c": '"',
        "\u201d": '"',
        "\u2018": "'",
        "\u2019": "'",
    }
    for orig, rep in substituicoes.items():
        texto = texto.replace(orig, rep)
        
    return texto.encode("latin-1", errors="replace").decode("latin-1")

class PDFRelatorio(FPDF):
    def header(self):
        self.set_text_color(76, 29, 149)
        self.set_font("helvetica", "B", 16)
        self.cell(0, 10, limpar_texto("SISTEMA DE GESTÃO - RELATÓRIO DE VENDAS"), ln=1, align="C")
        
        self.set_draw_color(139, 92, 246)
        self.set_line_width(0.5)
        self.line(10, 22, 200, 22)
        self.ln(10)

    def footer(self):
        self.set_y(-15)
        self.set_font("helvetica", "I", 8)
        self.set_text_color(156, 163, 175)
        
        data_atual = datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        self.cell(0, 10, limpar_texto(f"Gerado em: {data_atual}"), align="L")
        self.cell(0, 10, limpar_texto(f"Página {self.page_no()}/{{nb}}"), align="R")

def gerar_relatorio_pdf(caminho_arquivo, faturamento_total, total_pedidos, ranking_produtos):
    """
    Gera o arquivo PDF contendo os indicadores gerais de vendas e a tabela de produtos mais vendidos.
    
    :param caminho_arquivo: Caminho completo onde o PDF será gravado.
    :param faturamento_total: String formatada ou float representando o faturamento total.
    :param total_pedidos: Inteiro ou string representando o total de pedidos.
    :param ranking_produtos: Lista de tuplas/listas no formato (nome_produto, quantidade, valor_gerado_formatado)
    """
    pdf = PDFRelatorio()
    pdf.alias_nb_pages()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)
    
    pdf.set_font("helvetica", "B", 12)
    pdf.set_text_color(31, 41, 55)
    pdf.cell(0, 8, limpar_texto("1. Indicadores de Desempenho"), ln=1)
    pdf.ln(2)
    
    pdf.set_font("helvetica", "B", 10)
    pdf.set_fill_color(243, 244, 246)
    pdf.cell(92, 18, "", border=1, fill=True)
    
    x_atual = pdf.get_x()
    pdf.set_xy(12, pdf.get_y() + 2)
    pdf.set_font("helvetica", "", 8)
    pdf.set_text_color(107, 114, 128)
    pdf.cell(88, 4, limpar_texto("FATURAMENTO TOTAL ACUMULADO"), ln=1)
    pdf.set_x(12)
    pdf.set_font("helvetica", "B", 12)
    pdf.set_text_color(34, 197, 94)
    pdf.cell(88, 8, limpar_texto(str(faturamento_total)), ln=1)
    
    pdf.set_xy(x_atual + 92, pdf.get_y() - 14)
    pdf.cell(92, 18, "", border=1, fill=True)
    
    pdf.set_xy(x_atual + 94, pdf.get_y() + 2)
    pdf.set_font("helvetica", "", 8)
    pdf.set_text_color(107, 114, 128)
    pdf.cell(88, 4, limpar_texto("TOTAL DE PEDIDOS REALIZADOS"), ln=1)
    pdf.set_x(x_atual + 94)
    pdf.set_font("helvetica", "B", 12)
    pdf.set_text_color(139, 92, 246)
    pdf.cell(88, 8, limpar_texto(str(total_pedidos)), ln=1)
    
    pdf.set_xy(10, pdf.get_y() + 10)
    pdf.ln(10)
    
    pdf.set_font("helvetica", "B", 12)
    pdf.set_text_color(31, 41, 55)
    pdf.cell(0, 8, limpar_texto("2. Ranking de Produtos Mais Vendidos"), ln=1)
    pdf.ln(2)
    
    pdf.set_font("helvetica", "B", 10)
    pdf.set_fill_color(139, 92, 246)
    pdf.set_text_color(255, 255, 255)
    
    largura_pos = 20
    largura_nome = 85
    largura_qtd = 40
    largura_total = 45
    
    pdf.cell(largura_pos, 8, limpar_texto("Posição"), border=1, align="C", fill=True)
    pdf.cell(largura_nome, 8, limpar_texto("Produto"), border=1, align="L", fill=True)
    pdf.cell(largura_qtd, 8, limpar_texto("Qtd. Vendida"), border=1, align="C", fill=True)
    pdf.cell(largura_total, 8, limpar_texto("Total Gerado"), border=1, align="R", fill=True)
    pdf.ln()
    
    pdf.set_font("helvetica", "", 10)
    pdf.set_text_color(31, 41, 55)
    
    for i, produto in enumerate(ranking_produtos, 1):
        nome_prod, qtd, total_gerado = produto
        
        if i % 2 == 0:
            pdf.set_fill_color(249, 250, 251)
            fill_row = True
        else:
            fill_row = False
            
        pdf.cell(largura_pos, 8, limpar_texto(f"{i}º"), border=1, align="C", fill=fill_row)
        pdf.cell(largura_nome, 8, limpar_texto(nome_prod), border=1, align="L", fill=fill_row)
        pdf.cell(largura_qtd, 8, limpar_texto(str(qtd)), border=1, align="C", fill=fill_row)
        pdf.cell(largura_total, 8, limpar_texto(str(total_gerado)), border=1, align="R", fill=fill_row)
        pdf.ln()
        
    pdf.output(caminho_arquivo)
