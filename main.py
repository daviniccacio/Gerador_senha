# Importando as bibliotecas para a funcionalidade do aplicativo
import secrets
import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox

# Configurações da janela do CustomTkinter
ctk.set_default_color_theme("blue")
ctk.set_appearance_mode("dark")

# Criação do App
class GeradorSenha(ctk.CTk):
    # Função principal (função do aplicativo)
    def __init__(self):
        super().__init__()
        
        # Configurações da janela  
        self.title("RandomPassWord")
        self.geometry("400x150")
        self.resizable(False, False)
        
        # Configurando o frame principal da janela
        self.frame_principal = ctk.CTkFrame(self)
        self.frame_principal.pack(expand=True, fill="both")
        self.frame_principal.grid_columnconfigure(0, weight=1)
        
        ctk.CTkLabel(self.frame_principal, text="Gerador de Senhas Aleatórias", font=("Helvetica", 15, "bold")).grid(row=0, column=0, pady=(10, 0))
        
        # Frame que mostra a senha gerada
        self.frame_resultado = ctk.CTkFrame(self.frame_principal, fg_color="transparent")
        self.frame_resultado.grid(row=1, column=0, pady=15)
        
        self.senha_resultado = ctk.CTkLabel(self.frame_resultado, text="Senha gerada:", font=("Helvetica", 14, "bold"), text_color="#919CDD")
        self.senha_resultado.grid(row=0, column=0)
        self.senha = ctk.CTkLabel(self.frame_resultado, text="", font=("Helvetica", 14))
        self.senha.grid(row=0, column=1, padx=(5, 5))
        
        # Frame dos botões do aplicativo
        self.frame_botoes = ctk.CTkFrame(self.frame_principal, fg_color="transparent")
        self.frame_botoes.grid(row=2, column=0)
        self.botao_gerador = ctk.CTkButton(self.frame_botoes, text="Gerar senha", command=self.gerador_senha, font=("Helvetica", 12, "bold"), hover_color="#3d3838", corner_radius=20)
        self.botao_gerador.grid(row=0, column=0, pady=(0, 10), padx=5)
        self.botao_copiar = ctk.CTkButton(self.frame_botoes, text="Copiar", state="disabled", command=self.copiar_senha, font=("Helvetica", 12, "bold"), hover_color="#3d3838", corner_radius=20)
        self.botao_copiar.grid(row=0, column=1, pady=(0, 10), padx=5)
   
   # Função que gera a senha 
    def gerador_senha(self):
        senha = secrets.token_urlsafe(9) 
        self.senha.configure(text=f"{senha}", fg_color="#3D3838", corner_radius=20)
        self.botao_copiar.configure(state="enabled")
        
    # Função que copia a senha
    def copiar_senha(self):
        senha = self.senha.cget("text")
        self.clipboard_clear()
        self.clipboard_append(senha)
        
        messagebox.showinfo("Sucesso", "Senha copiada com sucesso!")
        
# Código que inicia e finaliza o aplicativo      
if __name__ == "__main__":
    app = GeradorSenha()
    app.mainloop()