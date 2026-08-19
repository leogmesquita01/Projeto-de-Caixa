from pathlib import Path

import customtkinter as ctk

from database.conexao import iniciar_banco
from gui.janela_principal import JanelaPrincipal

if __name__ == "__main__":
    caminho_banco = Path(__file__).parent / "database" / "banco.db"
    if not caminho_banco.exists():
        iniciar_banco()

    ctk.set_appearance_mode("dark")
    app = JanelaPrincipal()
    app.mainloop()