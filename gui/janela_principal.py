import customtkinter as ctk

from gui.tela_clientes import TelaClientes
from gui.tela_pedidos import TelaPedidos
from gui.tela_produtos import TelaProdutos
from gui.tela_relatorios import TelaRelatorios
from gui.tema import (
    COR_FUNDO,
    COR_PRIMARIA,
    COR_PRIMARIA_HOVER,
    COR_SIDEBAR,
    COR_TEXTO,
    FONTE_FAMILIA,
    TAMANHO_BOTAO,
)

ctk.set_appearance_mode("dark")

class JanelaPrincipal(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Sistema de Gestão")
        self.geometry("800x600")
        self.configure(fg_color=COR_FUNDO)
        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        fonte_botao = ctk.CTkFont(family=FONTE_FAMILIA, size=TAMANHO_BOTAO, weight="bold")

        self.sidebar = ctk.CTkFrame(self, width=160, fg_color=COR_SIDEBAR, corner_radius=0)
        self.sidebar.grid(row=0, column=0, sticky="nswe")

        ctk.CTkButton(self.sidebar, text="Clientes", font=fonte_botao,
                      fg_color=COR_PRIMARIA, hover_color=COR_PRIMARIA_HOVER, text_color=COR_TEXTO,
                      command=lambda: self.mostrar_tela("clientes")).pack(pady=10, padx=10, fill="x")
        ctk.CTkButton(self.sidebar, text="Produtos", font=fonte_botao,
                      fg_color=COR_PRIMARIA, hover_color=COR_PRIMARIA_HOVER, text_color=COR_TEXTO,
                      command=lambda: self.mostrar_tela("produtos")).pack(pady=10, padx=10, fill="x")
        ctk.CTkButton(self.sidebar, text="Pedidos", font=fonte_botao,
                      fg_color=COR_PRIMARIA, hover_color=COR_PRIMARIA_HOVER, text_color=COR_TEXTO,
                      command=lambda: self.mostrar_tela("pedidos")).pack(pady=10, padx=10, fill="x")
        ctk.CTkButton(self.sidebar, text="Relatórios", font=fonte_botao,
                      fg_color=COR_PRIMARIA, hover_color=COR_PRIMARIA_HOVER, text_color=COR_TEXTO,
                      command=lambda: self.mostrar_tela("relatorios")).pack(pady=10, padx=10, fill="x")

        self.conteudo = ctk.CTkFrame(self, fg_color=COR_FUNDO)
        self.conteudo.grid(row=0, column=1, sticky="nswe")
        self.conteudo.grid_rowconfigure(0, weight=1)
        self.conteudo.grid_columnconfigure(0, weight=1)

        self.tela_clientes = TelaClientes(self.conteudo)
        self.tela_produtos = TelaProdutos(self.conteudo)
        self.tela_pedidos = TelaPedidos(self.conteudo)
        self.tela_relatorios = TelaRelatorios(self.conteudo)
        self.telas = {
            "clientes": self.tela_clientes,
            "produtos": self.tela_produtos,
            "pedidos": self.tela_pedidos,
            "relatorios": self.tela_relatorios
        }
        self.mostrar_tela("clientes")

    def mostrar_tela(self, nome):
        for t in self.telas.values():
            t.grid_forget()
        
        tela = self.telas[nome]
        tela.grid(row=0, column=0, sticky="nswe")
        
        if nome == "clientes" and hasattr(tela, "carregar_clientes"):
            tela.carregar_clientes()
        elif nome == "produtos" and hasattr(tela, "carregar_produtos"):
            tela.carregar_produtos()
        elif nome == "pedidos":
            if hasattr(tela, "carregar_combos"):
                tela.carregar_combos()
            if hasattr(tela, "carregar_pedidos"):
                tela.carregar_pedidos()
        elif nome == "relatorios" and hasattr(tela, "carregar_relatorios"):
            tela.carregar_relatorios()