from tkinter import messagebox, ttk

import customtkinter as ctk

from gui.tema import (
    COR_BORDA,
    COR_ERRO,
    COR_ERRO_HOVER,
    COR_FUNDO,
    COR_PRIMARIA,
    COR_PRIMARIA_HOVER,
    COR_SUPERFICIE,
    COR_TEXTO,
    COR_TEXTO_SECUNDARIO,
    FONTE_FAMILIA,
    TAMANHO_BOTAO,
    TAMANHO_TEXTO,
    TAMANHO_TITULO,
)
from models.cliente import (
    atualizar_cliente,
    deletar_cliente,
    inserir_cliente,
    listar_clientes,
)


class TelaClientes(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color=COR_FUNDO)
        self.id_selecionado = None
        self.create_widgets()
        self.carregar_clientes()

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

        titulo = ctk.CTkLabel(self.frame_form, text="Clientes", font=fonte_titulo, text_color=COR_TEXTO)
        titulo.grid(row=0, column=0, columnspan=2, sticky="w", padx=15, pady=(15, 10))

        ctk.CTkLabel(self.frame_form, text="Nome", font=fonte_label, text_color=COR_TEXTO_SECUNDARIO).grid(row=1, column=0, sticky="w", padx=15)
        self.entry_nome = ctk.CTkEntry(self.frame_form, font=fonte_label)
        self.entry_nome.grid(row=2, column=0, sticky="we", padx=15, pady=(0, 10))

        ctk.CTkLabel(self.frame_form, text="Telefone", font=fonte_label, text_color=COR_TEXTO_SECUNDARIO).grid(row=1, column=1, sticky="w", padx=15)
        self.entry_telefone = ctk.CTkEntry(self.frame_form, font=fonte_label)
        self.entry_telefone.grid(row=2, column=1, sticky="we", padx=15, pady=(0, 10))

        ctk.CTkLabel(self.frame_form, text="Email", font=fonte_label, text_color=COR_TEXTO_SECUNDARIO).grid(row=3, column=0, sticky="w", padx=15)
        self.entry_email = ctk.CTkEntry(self.frame_form, font=fonte_label)
        self.entry_email.grid(row=4, column=0, sticky="we", padx=15, pady=(0, 10))

        ctk.CTkLabel(self.frame_form, text="Endereço", font=fonte_label, text_color=COR_TEXTO_SECUNDARIO).grid(row=3, column=1, sticky="w", padx=15)
        self.entry_endereco = ctk.CTkEntry(self.frame_form, font=fonte_label)
        self.entry_endereco.grid(row=4, column=1, sticky="we", padx=15, pady=(0, 10))

        # --- Botões de ação ---
        self.frame_botoes = ctk.CTkFrame(self.frame_form, fg_color="transparent")
        self.frame_botoes.grid(row=5, column=0, columnspan=2, sticky="w", padx=15, pady=(0, 15))

        ctk.CTkButton(self.frame_botoes, text="Salvar", font=fonte_botao,
                      fg_color=COR_PRIMARIA, hover_color=COR_PRIMARIA_HOVER, text_color=COR_TEXTO,
                      command=self.salvar_cliente).pack(side="left", padx=(0, 10))

        ctk.CTkButton(self.frame_botoes, text="Editar", font=fonte_botao,
                      fg_color=COR_PRIMARIA, hover_color=COR_PRIMARIA_HOVER, text_color=COR_TEXTO,
                      command=self.editar_cliente).pack(side="left", padx=(0, 10))

        ctk.CTkButton(self.frame_botoes, text="Excluir", font=fonte_botao,
                      fg_color=COR_ERRO, hover_color=COR_ERRO_HOVER, text_color=COR_TEXTO,
                      command=self.excluir_cliente).pack(side="left", padx=(0, 10))

        ctk.CTkButton(self.frame_botoes, text="Limpar", font=fonte_botao,
                      fg_color="transparent", border_width=1, border_color=COR_BORDA,
                      text_color=COR_TEXTO, hover_color=COR_BORDA,
                      command=self.limpar_formulario).pack(side="left")

        # --- Lista de clientes ---
        self.frame_lista = ctk.CTkFrame(self, fg_color=COR_SUPERFICIE, corner_radius=12)
        self.frame_lista.grid(row=1, column=0, sticky="nswe", padx=20, pady=(10, 20))
        self.frame_lista.grid_columnconfigure(0, weight=1)
        self.frame_lista.grid_rowconfigure(0, weight=1)

        self._estilizar_treeview()

        colunas = ("id", "nome", "telefone", "email", "endereco")
        self.tree = ttk.Treeview(self.frame_lista, columns=colunas, show="headings", style="Roxo.Treeview")
        self.tree.heading("id", text="ID")
        self.tree.heading("nome", text="Nome")
        self.tree.heading("telefone", text="Telefone")
        self.tree.heading("email", text="Email")
        self.tree.heading("endereco", text="Endereço")
        self.tree.column("id", width=40, anchor="center")
        self.tree.column("nome", width=130)
        self.tree.column("telefone", width=100)
        self.tree.column("email", width=160)
        self.tree.column("endereco", width=150)
        self.tree.grid(row=0, column=0, sticky="nswe", padx=(15, 0), pady=15)

        scrollbar = ctk.CTkScrollbar(self.frame_lista, command=self.tree.yview)
        scrollbar.grid(row=0, column=1, sticky="ns", padx=(0, 15), pady=15)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.bind("<<TreeviewSelect>>", self.selecionar_cliente)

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

    def carregar_clientes(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for cliente in listar_clientes():
            self.tree.insert("", "end", values=cliente)

    def selecionar_cliente(self, event):
        selecionado = self.tree.selection()
        if not selecionado:
            return
        valores = self.tree.item(selecionado[0], "values")
        self.id_selecionado = int(valores[0])
        self.entry_nome.delete(0, "end")
        self.entry_nome.insert(0, valores[1])
        self.entry_telefone.delete(0, "end")
        self.entry_telefone.insert(0, valores[2])
        self.entry_email.delete(0, "end")
        self.entry_email.insert(0, valores[3])
        self.entry_endereco.delete(0, "end")
        self.entry_endereco.insert(0, valores[4])

    def salvar_cliente(self):
        nome = self.entry_nome.get().strip()
        telefone = self.entry_telefone.get().strip()
        email = self.entry_email.get().strip()
        endereco = self.entry_endereco.get().strip()

        if not nome:
            messagebox.showwarning("Campo obrigatório", "Informe o nome do cliente.")
            return

        try:
            inserir_cliente(nome, telefone, email, endereco)
            self.limpar_formulario()
            self.carregar_clientes()
        except Exception as e: # noqa: BLE001
            messagebox.showerror("Erro ao salvar", str(e))

    def editar_cliente(self):
        if self.id_selecionado is None:
            messagebox.showwarning("Nenhum cliente selecionado", "Selecione um cliente na lista para editar.")
            return

        nome = self.entry_nome.get().strip()
        telefone = self.entry_telefone.get().strip()
        email = self.entry_email.get().strip()
        endereco = self.entry_endereco.get().strip()

        if not nome:
            messagebox.showwarning("Campo obrigatório", "Informe o nome do cliente.")
            return

        try:
            atualizar_cliente(self.id_selecionado, nome, telefone, email, endereco)
            self.limpar_formulario()
            self.carregar_clientes()
        except Exception as e:  # noqa: BLE001
            messagebox.showerror("Erro ao atualizar", str(e))

    def excluir_cliente(self):
        if self.id_selecionado is None:
            messagebox.showwarning("Nenhum cliente selecionado", "Selecione um cliente na lista para excluir.")
            return

        confirmar = messagebox.askyesno("Confirmar exclusão", "Tem certeza que deseja excluir este cliente?")
        if not confirmar:
            return

        try:
            deletar_cliente(self.id_selecionado)
            self.limpar_formulario()
            self.carregar_clientes()
        except Exception as e:  # noqa: BLE001
            messagebox.showerror("Erro ao excluir", str(e))

    def limpar_formulario(self):
        self.entry_nome.delete(0, "end")
        self.entry_telefone.delete(0, "end")
        self.entry_email.delete(0, "end")
        self.entry_endereco.delete(0, "end")
        self.id_selecionado = None
        self.tree.selection_remove(self.tree.selection())