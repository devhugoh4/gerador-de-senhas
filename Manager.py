import tkinter as tk
from tkinter import messagebox
import customtkinter as ctk
import random
import string


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

def gerar_senha():
    try:
        tamanho = int(entrada_tamanho.get())
        
        if tamanho < 4 or tamanho > 50:
            messagebox.showwarning("Atenção", "Use um tamanho entre 4 e 50 para sua segurança.")
            return

        caracteres = string.ascii_letters + string.digits + string.punctuation
        senha = ''.join(random.choice(caracteres) for i in range(tamanho))
        
    
        label_resultado.configure(text=senha, text_color="#2ecc71")
        
        botao_copiar.configure(state="normal")
        
    except ValueError:
        messagebox.showerror("Erro", "Por favor, digite apenas números no campo de tamanho.")

def copiar_senha():
    senha_gerada = label_resultado.cget("text")
    
    if senha_gerada and senha_gerada != "Password":
        try:
            janela.clipboard_clear()
            janela.clipboard_append(senha_gerada)
            messagebox.showinfo("Sucesso", "Senha copiada para a área de transferência!")
        except:
            messagebox.showerror("Erro", "Não foi possível copiar automaticamente.")


janela = ctk.CTk()
janela.title("Password generator")
janela.geometry("400x450") 


ctk.CTkLabel(
    master=janela, 
    text="🔐 Gerador de Senhas", 
    font=("Arial", 24, "bold"), 
    text_color="white"
).pack(pady=20)


ctk.CTkLabel(
    master=janela, 
    text="Tamanho da Senha:", 
    text_color="white", 
    font=("Arial", 12, "bold")
).pack(pady=(10, 0)) 

entrada_tamanho = ctk.CTkEntry(
    master=janela, 
    font=("Arial", 14), 
    width=100,            
    height=35, 
    justify='center',
    corner_radius=10,      
    fg_color="#ebebeb", 
    text_color="black", 
    border_color="#3498db" 
)
entrada_tamanho.insert(0, "12") 
entrada_tamanho.pack(pady=10)


botao_gerar = ctk.CTkButton(
    master=janela, 
    text="GERAR SENHA", 
    command=gerar_senha, 
    fg_color="#3498db",      
    hover_color="#2980b9",
    text_color="white",     
    font=("Arial", 14, "bold"), 
    width=200,               
    height=40,               
    corner_radius=20         
)
botao_gerar.pack(pady=10)


frame_resultado = ctk.CTkFrame(
    master=janela,
    fg_color="white",        
    border_color="#3498db",  
    border_width=2,          
    corner_radius=15         
)
frame_resultado.pack(pady=10)

label_resultado = ctk.CTkLabel(
    master=frame_resultado, 
    text="Password", 
    font=("Courier New", 16, "bold"), 
    text_color="gray",      
    width=300,               
    height=50
)
label_resultado.pack(padx=10, pady=5)


botao_copiar = ctk.CTkButton(
    master=janela, 
    text="Copiar Senha", 
    command=copiar_senha,
    fg_color="#34495e",       
    hover_color="#2c3e50",    
    text_color="white",
    font=("Arial", 14, "bold"), 
    width=200, 
    height=40,
    corner_radius=20,
    state="disabled" 
)
botao_copiar.pack(pady=5)


ctk.CTkLabel(
    master=janela, 
    text="Desenvolvido por: Hugo", 
    font=("Arial", 10, "bold"), 
    text_color="white"
).pack(side="bottom", pady=10)

janela.mainloop()