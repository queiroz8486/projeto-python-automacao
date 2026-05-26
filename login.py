"""Tela de login do projeto 3P GTI Automação.

Projeto: 3P GTI Automação
Objetivo: autenticar o usuário e abrir o menu principal.
Autor: grupo do projeto final de Python
Dependências: customtkinter, tkinter.
"""

import customtkinter as ctk
from tkinter import messagebox
from menu import abrir_menu

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

USUARIO_PADRAO = "admin"
SENHA_PADRAO = "1234"

app = ctk.CTk()
app.title("3P GTI Automação")
app.geometry("980x560")
app.resizable(False, False)
app.configure(fg_color="#020617")

# ================= FUNÇÃO LOGIN =================

def fazer_login():
    usuario = entrada_usuario.get().strip()
    senha = entrada_senha.get()

    if usuario == "" or senha == "":
        status_label.configure(text="Preencha usuário e senha.", text_color="#fca5a5")
        return

    if usuario == USUARIO_PADRAO and senha == SENHA_PADRAO:
        status_label.configure(text="Login realizado com sucesso!", text_color="#86efac")
        app.update_idletasks()
        app.after(300, lambda: messagebox.showinfo("SUCESSO", "Bem-vindo ao sistema!"))
        app.withdraw()
        try:
            abrir_menu()
        finally:
            app.deiconify()
            app.focus_force()
    else:
        status_label.configure(text="Usuário ou senha incorretos!", text_color="#fca5a5")
        entrada_senha.delete(0, "end")
        entrada_usuario.focus_set()

# ================= FRAME ESQUERDO =================

frame_esquerdo = ctk.CTkFrame(
    app,
    width=520,
    height=560,
    corner_radius=0,
    fg_color="#0f172a"
)
frame_esquerdo.pack(side="left", fill="both")

ctk.CTkLabel(
    frame_esquerdo,
    text="3P GTI\nAUTOMAÇÃO",
    font=("Arial", 40, "bold"),
    text_color="white"
).place(relx=0.5, rely=0.28, anchor="center")

ctk.CTkLabel(
    frame_esquerdo,
    text="Centralize automações, dados e tarefas em um único painel.",
    font=("Arial", 17),
    text_color="#cbd5e1",
    justify="center",
    wraplength=380
).place(relx=0.5, rely=0.46, anchor="center")

painel_info = ctk.CTkFrame(
    frame_esquerdo,
    corner_radius=24,
    fg_color="#111827",
    width=360,
    height=150
)
painel_info.place(relx=0.5, rely=0.68, anchor="center")

ctk.CTkLabel(
    painel_info,
    text="Acesso seguro",
    font=("Arial", 16, "bold"),
    text_color="#93c5fd"
).pack(pady=(18, 6))

ctk.CTkLabel(
    painel_info,
    text="• Login protegido\n• Interface organizada\n• Módulos integrados",
    font=("Arial", 14),
    text_color="#e2e8f0",
    justify="left"
).pack()

# ================= FRAME DIREITO =================

frame_direito = ctk.CTkFrame(
    app,
    width=460,
    height=560,
    corner_radius=0,
    fg_color="#111827"
)
frame_direito.pack(side="right", fill="both", expand=True)

ctk.CTkLabel(
    frame_direito,
    text="Bem-vindo de volta",
    font=("Arial", 30, "bold")
).place(relx=0.5, rely=0.16, anchor="center")

ctk.CTkLabel(
    frame_direito,
    text="Acesse o sistema com suas credenciais.",
    font=("Arial", 15),
    text_color="#94a3b8"
).place(relx=0.5, rely=0.24, anchor="center")

entrada_usuario = ctk.CTkEntry(
    frame_direito,
    placeholder_text="Usuário",
    width=320,
    height=48,
    corner_radius=16,
    font=("Arial", 15)
)
entrada_usuario.place(relx=0.5, rely=0.34, anchor="center")

entrada_senha = ctk.CTkEntry(
    frame_direito,
    placeholder_text="Senha",
    show="•",
    width=320,
    height=48,
    corner_radius=16,
    font=("Arial", 15)
)
entrada_senha.place(relx=0.5, rely=0.44, anchor="center")

btn_login = ctk.CTkButton(
    frame_direito,
    text="ENTRAR",
    width=320,
    height=52,
    corner_radius=16,
    font=("Arial", 18, "bold"),
    command=fazer_login,
    fg_color="#2563eb",
    hover_color="#1d4ed8"
)
btn_login.place(relx=0.5, rely=0.56, anchor="center")

status_label = ctk.CTkLabel(
    frame_direito,
    text="",
    font=("Arial", 14, "bold")
)
status_label.place(relx=0.5, rely=0.64, anchor="center")

ctk.CTkLabel(
    frame_direito,
    text="Credencial padrão: admin / 1234",
    font=("Arial", 13),
    text_color="#94a3b8"
).place(relx=0.5, rely=0.72, anchor="center")

ctk.CTkLabel(
    frame_direito,
    text="Projeto Final Python 2026",
    font=("Arial", 12),
    text_color="#64748b"
).place(relx=0.5, rely=0.94, anchor="center")

# ================= FOCUS E TECLA ENTER =================

app.after(120, lambda: entrada_usuario.focus_set())
app.bind("<Return>", lambda event: fazer_login())

app.mainloop()