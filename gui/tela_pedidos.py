from tkinter import messagebox, ttk

import customtkinter as ctk

from gui.tema import (
    COR_BORDA,
    COR_ERRO,
    COR_ERRO_HOVER,
    COR_FUNDO,
    COR_PRIMARIA,
    COR_PRIMARIA_HOVER,
    COR_SUCESSO,
    COR_SUPERFICIE,
    COR_TEXTO,
    COR_TEXTO_SECUNDARIO,
    FONTE_FAMILIA,
    TAMANHO_BOTAO,
    TAMANHO_TEXTO,
    TAMANHO_TITULO,
)
from models.cliente import listar_clientes
from models.pedido import (
    adicionar_item_pedido,
    atualizar_status_pedido,
    criar_pedido,
    deletar_pedido,
    listar_itens_pedido,
    listar_pedidos,
)
from models.produto import diminuir_estoque, listar_produtos

MAPA_STATUS_GUI_PARA_DB = {
    "Aberto": "aberto",
    "Em Andamento": "em andamento",
    "Concluído": "concluido",
    "Cancelado": "cancelado"
}
MAPA_STATUS_DB_PARA_GUI = {v: k for k, v in MAPA_STATUS_GUI_PARA_DB.items()}

class TelaPedidos(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color=COR_FUNDO)
        self.itens_carrinho = []
        self.create_widgets()
        self.carregar_combos()
        self.carregar_pedidos()
        self.id_pedido_selecionado = None

    def create_widgets(self):
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)
        fonte_titulo = ctk.CTkFont(family=FONTE_FAMILIA, size=TAMANHO_TITULO, weight="bold")
        fonte_label = ctk.CTkFont(family=FONTE_FAMILIA, size=TAMANHO_TEXTO)
        fonte_botao = ctk.CTkFont(family=FONTE_FAMILIA, size=TAMANHO_BOTAO, weight="bold")

        self.frame_form = ctk.CTkFrame(self, fg_color=COR_SUPERFICIE, corner_radius=12)
        self.frame_form.grid(row=0, column=0, sticky="nswe", padx=20, pady=(20, 10))
        self.frame_form.grid_columnconfigure(0, weight=1)
        self.frame_form.grid_columnconfigure(1, weight=1)
        self.frame_form.grid_columnconfigure(2, weight=0)
        self.frame_form.grid_columnconfigure(3, weight=0)

        titulo = ctk.CTkLabel(self.frame_form, text="Pedidos", font=fonte_titulo, text_color=COR_TEXTO)
        titulo.grid(row=0, column=0, columnspan=4, sticky="w", padx=15, pady=(15, 10))

        ctk.CTkLabel(self.frame_form, text="Cliente", font=fonte_label,
                     text_color=COR_TEXTO_SECUNDARIO).grid(row=1, column=0, columnspan=2, sticky="w", padx=15)
        self.combo_cliente = ctk.CTkComboBox(self.frame_form, font=fonte_label, values=[])
        self.combo_cliente.set("Selecione")
        self.combo_cliente.grid(row=2, column=0, columnspan=2, sticky="we", padx=15, pady=(0, 15))

        ctk.CTkLabel(self.frame_form, text="Produto", font=fonte_label,text_color=COR_TEXTO_SECUNDARIO).grid(row=3, column=0, sticky="w", padx=15)
        self.combo_produto = ctk.CTkComboBox(self.frame_form, font=fonte_label, values=[])
        self.combo_produto.set("Selecione")
        self.combo_produto.grid(row=4, column=0, sticky="we", padx=15, pady=(0, 15))

        ctk.CTkLabel(self.frame_form, text="Qtd", font=fonte_label,text_color=COR_TEXTO_SECUNDARIO).grid(row=3, column=1,sticky="w", padx=15)
        self.entry_quantidade = ctk.CTkEntry(self.frame_form, font=fonte_label, width=80)
        self.entry_quantidade.grid(row=4, column=1, sticky="w", padx=15, pady=(0, 15))

        ctk.CTkButton(self.frame_form, text="+ Adicionar", font=fonte_botao,fg_color=COR_PRIMARIA, hover_color=COR_PRIMARIA_HOVER, text_color=COR_TEXTO, command=self.adicionar_item).grid(row=4, column=2, sticky="w", padx=15, pady=(0, 15))

        self.frame_carrinho = ctk.CTkFrame(self, fg_color=COR_SUPERFICIE, corner_radius=12)
        self.frame_carrinho.grid(row=1, column=0, sticky="nswe", padx=20, pady=(10, 10))
        self.frame_carrinho.grid_columnconfigure(0, weight=1)
        self.frame_carrinho.grid_rowconfigure(0, weight=1)

        self._estilizar_treeview()

        colunas_carrinho = ("produto", "quantidade", "preco_unitario", "subtotal")
        self.tree_carrinho = ttk.Treeview(self.frame_carrinho, columns=colunas_carrinho, show="headings", style="Roxo.Treeview")
        self.tree_carrinho.heading("produto", text="Produto")
        self.tree_carrinho.heading("quantidade", text="Qtd")
        self.tree_carrinho.heading("preco_unitario", text="Preço Unit.")
        self.tree_carrinho.heading("subtotal", text="Subtotal")
        self.tree_carrinho.column("produto", width=180)
        self.tree_carrinho.column("quantidade", width=60, anchor="center")
        self.tree_carrinho.column("preco_unitario", width=100, anchor="center")
        self.tree_carrinho.column("subtotal", width=100, anchor="center")
        self.tree_carrinho.grid(row=0, column=0, sticky="nswe", padx=(15, 0), pady=15)

        scrollbar_carrinho = ctk.CTkScrollbar(self.frame_carrinho, command=self.tree_carrinho.yview)
        scrollbar_carrinho.grid(row=0, column=1, sticky="ns", padx=(0, 15), pady=15)
        self.tree_carrinho.configure(yscrollcommand=scrollbar_carrinho.set)

        self.frame_acoes = ctk.CTkFrame(self, fg_color="transparent")
        self.frame_acoes.grid(row=2, column=0, sticky="we", padx=20, pady=(0, 10))

        self.label_total = ctk.CTkLabel(self.frame_acoes, text="Total: R$ 0,00",font=fonte_titulo, text_color=COR_TEXTO)
        self.label_total.pack(side="left")

        ctk.CTkButton(self.frame_acoes, text="Finalizar Pedido", font=fonte_botao,fg_color=COR_PRIMARIA, hover_color=COR_PRIMARIA_HOVER, text_color=COR_TEXTO,command=self.finalizar_pedido).pack(side="right", padx=(10, 0))

        ctk.CTkButton(self.frame_acoes, text="Cancelar", font=fonte_botao,fg_color="transparent", border_width=1, border_color=COR_BORDA,text_color=COR_TEXTO, hover_color=COR_BORDA,command=self.cancelar_pedido).pack(side="right")

        self.frame_lista = ctk.CTkFrame(self, fg_color=COR_SUPERFICIE, corner_radius=12)
        self.frame_lista.grid(row=3, column=0, sticky="nswe", padx=20, pady=(10, 20))
        self.frame_lista.grid_columnconfigure(0, weight=3)
        self.frame_lista.grid_columnconfigure(1, weight=0)
        self.frame_lista.grid_columnconfigure(2, weight=2)
        self.frame_lista.grid_rowconfigure(0, weight=1)

        colunas_pedidos = ("id", "cliente_id", "status", "criado_em")
        self.tree_pedidos = ttk.Treeview(self.frame_lista, columns=colunas_pedidos,
                                          show="headings", style="Roxo.Treeview")
        self.tree_pedidos.heading("id", text="ID")
        self.tree_pedidos.heading("cliente_id", text="Cliente")
        self.tree_pedidos.heading("status", text="Status")
        self.tree_pedidos.heading("criado_em", text="Data")
        self.tree_pedidos.column("id", width=40, anchor="center")
        self.tree_pedidos.column("cliente_id", width=100, anchor="center")
        self.tree_pedidos.column("status", width=100, anchor="center")
        self.tree_pedidos.column("criado_em", width=140)
        self.tree_pedidos.grid(row=0, column=0, sticky="nswe", padx=(15, 0), pady=15)

        scrollbar_pedidos = ctk.CTkScrollbar(self.frame_lista, command=self.tree_pedidos.yview)
        scrollbar_pedidos.grid(row=0, column=1, sticky="ns", padx=(0, 15), pady=15)
        self.tree_pedidos.configure(yscrollcommand=scrollbar_pedidos.set)
        self.tree_pedidos.bind("<<TreeviewSelect>>", self.selecionar_pedido_historico)
        self.frame_status_pedido = ctk.CTkFrame(self.frame_lista, fg_color="transparent")
        self.frame_status_pedido.grid(row=0, column=2, sticky="nswe", padx=15, pady=15)
        self.frame_status_pedido.grid_columnconfigure(0, weight=1)

        fonte_label_bold = ctk.CTkFont(family=FONTE_FAMILIA, size=TAMANHO_TEXTO, weight="bold")
        fonte_label = ctk.CTkFont(family=FONTE_FAMILIA, size=TAMANHO_TEXTO)
        fonte_botao = ctk.CTkFont(family=FONTE_FAMILIA, size=TAMANHO_BOTAO)
        ctk.CTkLabel(self.frame_status_pedido, text="Ações do Pedido", font=fonte_label_bold, text_color=COR_TEXTO).pack(pady=(0, 15))

        self.label_pedido_selecionado = ctk.CTkLabel(self.frame_status_pedido, text="Selecione um pedido...", font=fonte_label, text_color=COR_TEXTO_SECUNDARIO)
        self.label_pedido_selecionado.pack(pady=(0, 15))

        self.btn_concluir = ctk.CTkButton(self.frame_status_pedido, text="Concluir Pedido", font=fonte_botao,
                                          fg_color=COR_SUCESSO, hover_color="#16a34a", text_color=COR_TEXTO,
                                          command=lambda: self.alterar_status("concluido"))
        self.btn_concluir.pack(pady=5, fill="x")

        self.btn_andamento = ctk.CTkButton(self.frame_status_pedido, text="Em Andamento", font=fonte_botao,
                                           fg_color=COR_PRIMARIA, hover_color=COR_PRIMARIA_HOVER, text_color=COR_TEXTO,
                                           command=lambda: self.alterar_status("em andamento"))
        self.btn_andamento.pack(pady=5, fill="x")

        self.btn_cancelar = ctk.CTkButton(self.frame_status_pedido, text="Cancelar Pedido", font=fonte_botao,
                                          fg_color=COR_ERRO, hover_color=COR_ERRO_HOVER, text_color=COR_TEXTO,
                                          command=lambda: self.alterar_status("cancelado"))
        self.btn_cancelar.pack(pady=5, fill="x")

        self.btn_excluir = ctk.CTkButton(self.frame_status_pedido, text="Excluir Pedido", font=fonte_botao,
                                         fg_color="transparent", border_width=1, border_color=COR_ERRO,
                                         text_color=COR_ERRO, hover_color="#7f1d1d",
                                         command=self.excluir_pedido)
        self.btn_excluir.pack(pady=(15, 0), fill="x")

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

    def carregar_combos(self):
        clientes = listar_clientes()
        self.mapa_clientes = {cliente[1]: cliente[0] for cliente in clientes}
        self.combo_cliente.configure(values=list(self.mapa_clientes.keys()))

        produtos = listar_produtos()
        self.mapa_produtos = {produto[1]: {"id": produto[0], "preco": produto[3], "estoque": produto[4]} for produto in produtos}
        self.mapa_produtos_inverso = {produto[0]: produto[1] for produto in produtos}
        self.combo_produto.configure(values=list(self.mapa_produtos.keys()))


    def adicionar_item(self):
        produto_selecionado = self.combo_produto.get()
        quantidade_texto = self.entry_quantidade.get().strip()
        if produto_selecionado not in self.mapa_produtos:
            messagebox.showwarning("Produto inválido", "Selecione um produto válido.")
            return

        try:
            quantidade = int(quantidade_texto)
            if quantidade <= 0:
                raise ValueError
        except ValueError:
            messagebox.showwarning("Quantidade inválida", "Informe uma quantidade inteira maior que zero.")
            return

        produto_info = self.mapa_produtos[produto_selecionado]
        estoque_disponivel = produto_info["estoque"]

        if quantidade > estoque_disponivel:
            messagebox.showwarning("Estoque insuficiente", f"Estoque insuficiente! Disponível em estoque: {estoque_disponivel}")
            return

        self.itens_carrinho.append({
        "produto_id": produto_info["id"],
        "produto_nome": produto_selecionado,
        "quantidade": quantidade,
        "preco_unitario": produto_info["preco"],
        "subtotal": produto_info["preco"] * quantidade
        })

        self.tree_carrinho.insert("", "end", values=(
        produto_selecionado,
        quantidade,
        f"R$ {produto_info['preco']:.2f}",
        f"R$ {produto_info['preco'] * quantidade:.2f}"))

        self.entry_quantidade.delete(0, "end")
        self.atualizar_total()

    def atualizar_total(self):
        total = sum(item["subtotal"] for item in self.itens_carrinho)
        self.label_total.configure(text=f"Total: R$ {total:.2f}")

    def finalizar_pedido(self):
        cliente_selecionado = self.combo_cliente.get()
        if cliente_selecionado not in self.mapa_clientes:
            messagebox.showwarning("Cliente inválido", "Selecione um cliente válido.")
            return

        if not self.itens_carrinho:
            messagebox.showwarning("Carrinho vazio", "Adicione pelo menos um item ao carrinho antes de finalizar o pedido.")
            return

        cliente_id = self.mapa_clientes[cliente_selecionado]
        pedido_id = criar_pedido(cliente_id)
        
        if pedido_id is None:
            messagebox.showerror("Erro", "Ocorreu um erro ao criar o pedido. Tente novamente.")
            return

        for item in self.itens_carrinho:
            adicionar_item_pedido(pedido_id, item["produto_id"], item["quantidade"], item["preco_unitario"])
            diminuir_estoque(item["produto_id"], item["quantidade"])

        messagebox.showinfo("Pedido finalizado", f"Pedido {pedido_id} finalizado com sucesso!")
        self.cancelar_pedido()
        self.carregar_pedidos()
    
    def cancelar_pedido(self):
        self.itens_carrinho.clear()
        for item in self.tree_carrinho.get_children():
            self.tree_carrinho.delete(item)
        self.atualizar_total()
        self.combo_cliente.set("Selecione")
        self.combo_produto.set("Selecione")
        self.id_pedido_selecionado = None
        self.label_pedido_selecionado.configure(text="Selecione um pedido...")

    def carregar_pedidos(self):
        for item in self.tree_pedidos.get_children():
            self.tree_pedidos.delete(item)

        pedidos = listar_pedidos()
        for pedido in pedidos:
            self.tree_pedidos.insert("", "end", values=pedido)

    def selecionar_pedido_historico(self, event):
        item_selecionado = self.tree_pedidos.selection()
        if not item_selecionado:
            return

        pedido_id = self.tree_pedidos.item(item_selecionado[0])["values"][0]
        self.id_pedido_selecionado = pedido_id
        self.label_pedido_selecionado.configure(text=f"Pedido {pedido_id} selecionado")
        itens_pedido = listar_itens_pedido(pedido_id)


        for item in self.tree_carrinho.get_children():
            self.tree_carrinho.delete(item)
        self.itens_carrinho.clear()

        for item in itens_pedido:
            produto_nome = item[5]
            quantidade = item[3]
            preco_unitario = item[4]
            subtotal = quantidade * preco_unitario

            self.itens_carrinho.append({
                "produto_id": item[2],
                "produto_nome": produto_nome,
                "quantidade": quantidade,
                "preco_unitario": preco_unitario,
                "subtotal": subtotal
            })

            self.tree_carrinho.insert("", "end", values=(
                produto_nome,
                quantidade,
                f"R$ {preco_unitario:.2f}",
                f"R$ {subtotal:.2f}"
            ))

        self.atualizar_total()

    def alterar_status(self, novo_status):
        if self.id_pedido_selecionado is None:
            messagebox.showerror("Erro", "Nenhum pedido selecionado.")
            return

        aconfirmar = messagebox.askyesno("Confirmar", f"Tem certeza que deseja alterar o status do pedido {self.id_pedido_selecionado} para '{MAPA_STATUS_DB_PARA_GUI[novo_status]}'?")
        if not aconfirmar:
            return
        sucesso = atualizar_status_pedido(self.id_pedido_selecionado, novo_status)
        if sucesso:
            messagebox.showinfo("Sucesso", f"Status do pedido {self.id_pedido_selecionado} alterado para '{MAPA_STATUS_DB_PARA_GUI[novo_status]}'.")
            self.carregar_pedidos()
        else:
            messagebox.showerror("Erro", "Ocorreu um erro ao alterar o status do pedido. Tente novamente.")

    def excluir_pedido(self):
        if self.id_pedido_selecionado is None:
            messagebox.showwarning("Nenhum pedido selecionado", "Selecione um pedido no histórico para excluir.")
            return

        confirmar = messagebox.askyesno("Confirmar exclusão", f"Tem certeza que deseja EXCLUIR permanentemente o pedido #{self.id_pedido_selecionado}?\nEsta ação apagará todos os dados dele e não poderá ser desfeita.")
        if not confirmar:
            return

        sucesso = deletar_pedido(self.id_pedido_selecionado)
        
        if sucesso:
            messagebox.showinfo("Sucesso", f"Pedido #{self.id_pedido_selecionado} excluído permanentemente.")
            self.carregar_pedidos()
            self.cancelar_pedido()
        else:
            messagebox.showerror("Erro", "Não foi possível excluir o pedido.")