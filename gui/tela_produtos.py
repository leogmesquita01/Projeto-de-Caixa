from tkinter import ttk, messagebox
import customtkinter as ctk
from models.produto import inserir_produto, listar_produtos, atualizar_produto, deletar_produto
from gui.tema import (
    COR_FUNDO, COR_SUPERFICIE, COR_PRIMARIA, COR_PRIMARIA_HOVER,
    COR_TEXTO, COR_TEXTO_SECUNDARIO, COR_BORDA, COR_ERRO, COR_ERRO_HOVER,
    FONTE_FAMILIA, TAMANHO_TITULO, TAMANHO_TEXTO, TAMANHO_BOTAO
)


class TelaProdutos(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color=COR_FUNDO)
        self.id_selecionado = None
        self.create_widgets()
        self.carregar_produtos()

    def create_widgets(self):
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        fonte_titulo = ctk.CTkFont(family=FONTE_FAMILIA, size=TAMANHO_TITULO, weight="bold")
        fonte_label = ctk.CTkFont(family=FONTE_FAMILIA, size=TAMANHO_TEXTO)
        fonte_botao = ctk.CTkFont(family=FONTE_FAMILIA, size=TAMANHO_BOTAO, weight="bold")

        # --- Formulário ---
        self.frame_form = ctk.CTkFrame(self, fg_color=COR_SUPERFICIE, corner_radius=12)
        self.frame_form.grid(row=0, column=0, sticky="nswe", padx=20, pady=(20, 10))
        self.frame_form.grid_columnconfigure(0, weight=1)
        self.frame_form.grid_columnconfigure(1, weight=1)

        titulo = ctk.CTkLabel(self.frame_form, text="Produtos", font=fonte_titulo, text_color=COR_TEXTO)
        titulo.grid(row=0, column=0, columnspan=2, sticky="w", padx=15, pady=(15, 10))

        ctk.CTkLabel(self.frame_form, text="Nome", font=fonte_label, text_color=COR_TEXTO_SECUNDARIO).grid(row=1, column=0, sticky="w", padx=15)
        self.entry_nome = ctk.CTkEntry(self.frame_form, font=fonte_label)
        self.entry_nome.grid(row=2, column=0, sticky="we", padx=15, pady=(0, 10))

        ctk.CTkLabel(self.frame_form, text="Descrição", font=fonte_label, text_color=COR_TEXTO_SECUNDARIO).grid(row=1, column=1, sticky="w", padx=15)
        self.entry_descricao = ctk.CTkEntry(self.frame_form, font=fonte_label)
        self.entry_descricao.grid(row=2, column=1, sticky="we", padx=15, pady=(0, 10))

        ctk.CTkLabel(self.frame_form, text="Preço", font=fonte_label, text_color=COR_TEXTO_SECUNDARIO).grid(row=3, column=0, sticky="w", padx=15)
        self.entry_preco = ctk.CTkEntry(self.frame_form, font=fonte_label)
        self.entry_preco.grid(row=4, column=0, sticky="we", padx=15, pady=(0, 10))

        ctk.CTkLabel(self.frame_form, text="Estoque", font=fonte_label, text_color=COR_TEXTO_SECUNDARIO).grid(row=3, column=1, sticky="w", padx=15)
        self.entry_estoque = ctk.CTkEntry(self.frame_form, font=fonte_label)
        self.entry_estoque.grid(row=4, column=1, sticky="we", padx=15, pady=(0, 10))

        self.frame_botoes = ctk.CTkFrame(self.frame_form, fg_color="transparent")
        self.frame_botoes.grid(row=5, column=0, columnspan=2, sticky="w", padx=15, pady=(0, 15))

        ctk.CTkButton(self.frame_botoes, text="Salvar", font=fonte_botao,
                      fg_color=COR_PRIMARIA, hover_color=COR_PRIMARIA_HOVER, text_color=COR_TEXTO,
                      command=self.salvar_produto).pack(side="left", padx=(0, 10))

        ctk.CTkButton(self.frame_botoes, text="Editar", font=fonte_botao,
                      fg_color=COR_PRIMARIA, hover_color=COR_PRIMARIA_HOVER, text_color=COR_TEXTO,
                      command=self.editar_produto).pack(side="left", padx=(0, 10))

        ctk.CTkButton(self.frame_botoes, text="Excluir", font=fonte_botao,
                      fg_color=COR_ERRO, hover_color=COR_ERRO_HOVER, text_color=COR_TEXTO,
                      command=self.excluir_produto).pack(side="left", padx=(0, 10))

        ctk.CTkButton(self.frame_botoes, text="Limpar", font=fonte_botao,
                      fg_color="transparent", border_width=1, border_color=COR_BORDA,
                      text_color=COR_TEXTO, hover_color=COR_BORDA,
                      command=self.limpar_formulario).pack(side="left")

        # --- Lista de produtos ---
        self.frame_lista = ctk.CTkFrame(self, fg_color=COR_SUPERFICIE, corner_radius=12)
        self.frame_lista.grid(row=1, column=0, sticky="nswe", padx=20, pady=(10, 20))
        self.frame_lista.grid_columnconfigure(0, weight=1)
        self.frame_lista.grid_rowconfigure(0, weight=1)

        self._estilizar_treeview()

        colunas = ("id", "nome", "descricao", "preco", "estoque")
        self.tree = ttk.Treeview(self.frame_lista, columns=colunas, show="headings", style="Roxo.Treeview")
        self.tree.heading("id", text="ID")
        self.tree.heading("nome", text="Nome")
        self.tree.heading("descricao", text="Descrição")
        self.tree.heading("preco", text="Preço")
        self.tree.heading("estoque", text="Estoque")
        self.tree.column("id", width=40, anchor="center")
        self.tree.column("nome", width=150)
        self.tree.column("descricao", width=200)
        self.tree.column("preco", width=100, anchor="center")
        self.tree.column("estoque", width=90, anchor="center")
        self.tree.grid(row=0, column=0, sticky="nswe", padx=(15, 0), pady=15)

        scrollbar = ctk.CTkScrollbar(self.frame_lista, command=self.tree.yview)
        scrollbar.grid(row=0, column=1, sticky="ns", padx=(0, 15), pady=15)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.bind("<<TreeviewSelect>>", self.selecionar_produto)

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

    def carregar_produtos(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for produto in listar_produtos():
            preco_formatado = f"R$ {produto[3]:.2f}"
            produto = (produto[0], produto[1], produto[2], preco_formatado, produto[4])
            self.tree.insert("", "end", values=produto)

    def selecionar_produto(self, event):
        selecionado = self.tree.selection()
        if not selecionado:
            return
        valores = self.tree.item(selecionado[0], "values")
        self.id_selecionado = int(valores[0])
        self.entry_nome.delete(0, "end")
        self.entry_nome.insert(0, valores[1])
        self.entry_descricao.delete(0, "end")
        self.entry_descricao.insert(0, valores[2])
        self.entry_preco.delete(0, "end")
        preco_limpo = valores[3].replace("R$", "").strip()
        self.entry_preco.insert(0, preco_limpo)
        self.entry_estoque.delete(0, "end")
        self.entry_estoque.insert(0, valores[4])

    def salvar_produto(self):
        nome = self.entry_nome.get().strip()
        descricao = self.entry_descricao.get().strip()
        preco_texto = self.entry_preco.get().strip()
        estoque_texto = self.entry_estoque.get().strip()

        if not nome:
            messagebox.showwarning("Campo obrigatório", "Informe o nome do produto.")
            return

        try:
            preco_limpo = preco_texto.replace("R$", "").replace(",", ".").strip()
            preco = float(preco_limpo)
            estoque = int(estoque_texto)
        except ValueError:
            messagebox.showwarning("Valor inválido", "Preço deve ser um número (ex: 19.90) e Estoque um número inteiro (ex: 10).")
            return

        try:
            inserir_produto(nome, descricao, preco, estoque)
            self.limpar_formulario()
            self.carregar_produtos()
        except Exception as e:
            messagebox.showerror("Erro ao salvar", str(e))

    def editar_produto(self):
        if self.id_selecionado is None:
            messagebox.showwarning("Nenhum produto selecionado", "Selecione um produto na lista para editar.")
            return

        nome = self.entry_nome.get().strip()
        descricao = self.entry_descricao.get().strip()
        preco_texto = self.entry_preco.get().strip()
        estoque_texto = self.entry_estoque.get().strip()

        if not nome:
            messagebox.showwarning("Campo obrigatório", "Informe o nome do produto.")
            return

        try:
            preco_limpo = preco_texto.replace("R$", "").replace(",", ".").strip()
            preco = float(preco_limpo)
            estoque = int(estoque_texto)
        except ValueError:
            messagebox.showwarning("Valor inválido", "Preço deve ser um número (ex: 19.90) e Estoque um número inteiro (ex: 10).")
            return

        try:
            atualizar_produto(self.id_selecionado, nome, descricao, preco, estoque)
            self.limpar_formulario()
            self.carregar_produtos()
        except Exception as e:
            messagebox.showerror("Erro ao atualizar", str(e))

    def excluir_produto(self):
        if self.id_selecionado is None:
            messagebox.showwarning("Nenhum produto selecionado", "Selecione um produto na lista para excluir.")
            return

        confirmar = messagebox.askyesno("Confirmar exclusão", "Tem certeza que deseja excluir este produto?")
        if not confirmar:
            return

        try:
            deletar_produto(self.id_selecionado)
            self.limpar_formulario()
            self.carregar_produtos()
        except Exception as e:
            messagebox.showerror("Erro ao excluir", str(e))

    def limpar_formulario(self):
        self.entry_nome.delete(0, "end")
        self.entry_descricao.delete(0, "end")
        self.entry_preco.delete(0, "end")
        self.entry_estoque.delete(0, "end")
        self.id_selecionado = None
        self.tree.selection_remove(self.tree.selection())