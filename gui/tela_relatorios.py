from tkinter import ttk, messagebox, filedialog
import customtkinter as ctk
from models.pedido import listar_pedidos, listar_itens_pedido
from models.produto import listar_produtos
from gui.tema import (
    COR_FUNDO, COR_SUPERFICIE, COR_PRIMARIA, COR_PRIMARIA_HOVER,
    COR_TEXTO, COR_TEXTO_SECUNDARIO, COR_BORDA,
    FONTE_FAMILIA, TAMANHO_TITULO, TAMANHO_TEXTO, TAMANHO_BOTAO
)


class TelaRelatorios(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color=COR_FUNDO)
        self.total_vendido_valor = 0.0
        self.total_pedidos_qtd = 0
        self.ranking_dados = []
        self.create_widgets()
        self.carregar_relatorios()

    def create_widgets(self):
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(2, weight=1)

        fonte_titulo = ctk.CTkFont(family=FONTE_FAMILIA, size=TAMANHO_TITULO, weight="bold")
        fonte_label = ctk.CTkFont(family=FONTE_FAMILIA, size=TAMANHO_TEXTO)
        fonte_botao = ctk.CTkFont(family=FONTE_FAMILIA, size=TAMANHO_BOTAO, weight="bold")
        fonte_numero = ctk.CTkFont(family=FONTE_FAMILIA, size=28, weight="bold")

        titulo = ctk.CTkLabel(self, text="Relatórios", font=fonte_titulo, text_color=COR_TEXTO)
        titulo.grid(row=0, column=0, columnspan=2, sticky="w", padx=20, pady=(20, 10))

        self.card_total_vendido = ctk.CTkFrame(self, fg_color=COR_SUPERFICIE, corner_radius=12)
        self.card_total_vendido.grid(row=1, column=0, sticky="nswe", padx=(20, 10), pady=(0, 10))

        ctk.CTkLabel(self.card_total_vendido, text="Total Vendido", font=fonte_label,
                     text_color=COR_TEXTO_SECUNDARIO).pack(anchor="w", padx=15, pady=(15, 0))
        self.label_total_vendido = ctk.CTkLabel(self.card_total_vendido, text="R$ 0,00",
                                                 font=fonte_numero, text_color=COR_TEXTO)
        self.label_total_vendido.pack(anchor="w", padx=15, pady=(0, 15))

        self.card_total_pedidos = ctk.CTkFrame(self, fg_color=COR_SUPERFICIE, corner_radius=12)
        self.card_total_pedidos.grid(row=1, column=1, sticky="nswe", padx=(10, 20), pady=(0, 10))

        ctk.CTkLabel(self.card_total_pedidos, text="Total de Pedidos", font=fonte_label,
                     text_color=COR_TEXTO_SECUNDARIO).pack(anchor="w", padx=15, pady=(15, 0))
        self.label_total_pedidos = ctk.CTkLabel(self.card_total_pedidos, text="0",
                                                 font=fonte_numero, text_color=COR_TEXTO)
        self.label_total_pedidos.pack(anchor="w", padx=15, pady=(0, 15))

        # --- Botões de Ação ---
        self.frame_botoes = ctk.CTkFrame(self, fg_color="transparent")
        self.frame_botoes.grid(row=0, column=1, sticky="e", padx=20, pady=(20, 10))

        self.btn_exportar = ctk.CTkButton(
            self.frame_botoes, text="Exportar PDF", font=fonte_botao,
            fg_color=COR_PRIMARIA, hover_color=COR_PRIMARIA_HOVER, text_color=COR_TEXTO,
            command=self.exportar_pdf
        )
        self.btn_exportar.pack(side="right", padx=(10, 0))

        self.btn_atualizar = ctk.CTkButton(
            self.frame_botoes, text="Atualizar", font=fonte_botao,
            fg_color="transparent", border_width=1, border_color=COR_BORDA,
            text_color=COR_TEXTO, hover_color=COR_BORDA,
            command=self.carregar_relatorios
        )
        self.btn_atualizar.pack(side="right")

        # --- Treeview: produtos mais vendidos ---
        self.frame_ranking = ctk.CTkFrame(self, fg_color=COR_SUPERFICIE, corner_radius=12)
        self.frame_ranking.grid(row=2, column=0, columnspan=2, sticky="nswe", padx=20, pady=(10, 20))
        self.frame_ranking.grid_columnconfigure(0, weight=1)
        self.frame_ranking.grid_rowconfigure(1, weight=1)

        ctk.CTkLabel(self.frame_ranking, text="Produtos mais vendidos", font=fonte_label,
                     text_color=COR_TEXTO_SECUNDARIO).grid(row=0, column=0, sticky="w", padx=15, pady=(15, 5))

        self._estilizar_treeview()

        colunas = ("produto", "quantidade_vendida", "total_gerado")
        self.tree_ranking = ttk.Treeview(self.frame_ranking, columns=colunas,
                                          show="headings", style="Roxo.Treeview")
        self.tree_ranking.heading("produto", text="Produto")
        self.tree_ranking.heading("quantidade_vendida", text="Qtd. Vendida")
        self.tree_ranking.heading("total_gerado", text="Total Gerado")
        self.tree_ranking.column("produto", width=200)
        self.tree_ranking.column("quantidade_vendida", width=120, anchor="center")
        self.tree_ranking.column("total_gerado", width=120, anchor="center")
        self.tree_ranking.grid(row=1, column=0, sticky="nswe", padx=(15, 0), pady=(0, 15))

        scrollbar = ctk.CTkScrollbar(self.frame_ranking, command=self.tree_ranking.yview)
        scrollbar.grid(row=1, column=1, sticky="ns", padx=(0, 15), pady=(0, 15))
        self.tree_ranking.configure(yscrollcommand=scrollbar.set)

    def _estilizar_treeview(self):
        estilo = ttk.Style()
        estilo.theme_use("clam")
        estilo.configure("Roxo.Treeview",
                          background=COR_SUPERFICIE,
                          foreground=COR_TEXTO,
                          fieldbackground=COR_SUPERFICIE,
                          borderwidth=0,
                          rowheight=28)
        estilo.configure("Roxo.Treeview.Heading",
                          background=COR_PRIMARIA,
                          foreground=COR_TEXTO,
                          borderwidth=0)
        estilo.map("Roxo.Treeview",
                   background=[("selected", COR_PRIMARIA_HOVER)],
                   foreground=[("selected", COR_TEXTO)])

    # --- MÉTODOS QUE AINDA FALTAM IMPLEMENTAR ---

    def carregar_relatorios(self):
        """
        Ideia geral:
        1. Buscar todos os pedidos (listar_pedidos)
        2. Para cada pedido, buscar seus itens (listar_itens_pedido)
        3. Ir somando: total vendido geral, quantidade por produto, valor gerado por produto
        4. Atualizar os labels dos cards (label_total_vendido, label_total_pedidos)
        5. Popular a tree_ranking com o resultado (ordenado do mais vendido pro menos)
        """
        pedidos = listar_pedidos()
        produtos_por_id = {
            produto[0]: produto[1]
            for produto in listar_produtos()
        }

        total_vendido = 0
        vendas_por_produto = {}

        for pedido in pedidos:
            if pedido[2] != "concluido":
                continue
            for item in listar_itens_pedido(pedido[0]):
                produto_id = item[2]
                quantidade = item[3]
                valor_gerado = quantidade * item[4]

                total_vendido += valor_gerado

                if produto_id not in vendas_por_produto:
                    vendas_por_produto[produto_id] = {
                        "quantidade": 0,
                        "total": 0,
                    }

                vendas_por_produto[produto_id]["quantidade"] += quantidade
                vendas_por_produto[produto_id]["total"] += valor_gerado

        self.label_total_vendido.configure(
            text=f"R$ {total_vendido:.2f}".replace(".", ",")
        )
        self.label_total_pedidos.configure(text=str(len(pedidos)))

        for linha in self.tree_ranking.get_children():
            self.tree_ranking.delete(linha)

        ranking = sorted(
            vendas_por_produto.items(),
            key=lambda venda: (-venda[1]["quantidade"], -venda[1]["total"]),
        )

        self.total_vendido_valor = total_vendido
        self.total_pedidos_qtd = len(pedidos)
        self.ranking_dados = []

        for produto_id, venda in ranking:
            nome_produto = produtos_por_id.get(
                produto_id, f"Produto #{produto_id}"
            )
            total_formatado = f"R$ {venda['total']:.2f}".replace(".", ",")
            self.tree_ranking.insert("", "end", values=(
                nome_produto,
                venda["quantidade"],
                total_formatado,
            ))
            self.ranking_dados.append((
                nome_produto,
                venda["quantidade"],
                total_formatado
            ))

    def exportar_pdf(self):
        if not hasattr(self, "ranking_dados") or not self.ranking_dados:
            messagebox.showwarning("Sem dados", "Não há dados disponíveis para exportar. Tente atualizar primeiro.")
            return

        caminho_arquivo = filedialog.asksaveasfilename(
            defaultextension=".pdf",
            filetypes=[("Arquivos PDF", "*.pdf")],
            initialfile="relatorio_vendas.pdf",
            title="Salvar Relatório de Vendas"
        )
        
        if not caminho_arquivo:
            return

        try:
            from relatorios.gerador_pdf import gerar_relatorio_pdf
            
            faturamento_texto = f"R$ {self.total_vendido_valor:.2f}".replace(".", ",")
            
            gerar_relatorio_pdf(
                caminho_arquivo=caminho_arquivo,
                faturamento_total=faturamento_texto,
                total_pedidos=self.total_pedidos_qtd,
                ranking_produtos=self.ranking_dados
            )
            
            messagebox.showinfo("Sucesso", "Relatório PDF exportado com sucesso!")
        except Exception as e:
            messagebox.showerror("Erro ao exportar", f"Ocorreu um erro ao gerar o PDF:\n{e}")
    
