"""Menu principal do projeto 3P GTI Automação.

Projeto: 3P GTI Automação
Objetivo: centralizar o acesso aos módulos do sistema.
Autor: grupo do projeto final de Python
Dependências: customtkinter.
"""

import customtkinter as ctk

from calculadora import abrir_calculadora
from cambio import abrir_cambio
from email_auto import abrir_email
from excel_auto import abrir_excel

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


def criar_card(frame_pai, icone, titulo, descricao, comando, status_label):
    card = ctk.CTkFrame(
        frame_pai,
        width=260,
        height=210,
        corner_radius=24,
        fg_color="#18181b",
        border_color="#2563eb",
        border_width=2
    )

    def destacar(event=None):
        card.configure(fg_color="#1e293b", border_color="#38bdf8")

    def resetar(event=None):
        card.configure(fg_color="#18181b", border_color="#2563eb")

    card.bind("<Enter>", destacar)
    card.bind("<Leave>", resetar)

    ctk.CTkLabel(card, text=icone, font=("Arial", 44)).pack(pady=(14, 4))
    ctk.CTkLabel(
        card,
        text=titulo,
        font=("Arial", 18, "bold"),
        text_color="#f1f5f9"
    ).pack()
    ctk.CTkLabel(
        card,
        text=descricao,
        font=("Arial", 13),
        text_color="#cbd5e1"
    ).pack(pady=(8, 10))
    ctk.CTkButton(
        card,
        text="ABRIR",
        width=140,
        height=38,
        command=lambda: [status_label.configure(text=f"Abrindo {titulo}...", text_color="#93c5fd"), comando()],
        fg_color="#2563eb",
        hover_color="#1d4ed8",
        corner_radius=14
    ).pack(pady=(0, 8))

    return card


def abrir_menu():
    menu = ctk.CTk()
    menu.title("3P GTI Automação")
    menu.geometry("1100x780")
    menu.resizable(False, False)
    menu.configure(fg_color="#020617")

    header = ctk.CTkFrame(menu, fg_color="transparent")
    header.pack(fill="x", padx=36, pady=(24, 8))
    ctk.CTkLabel(
        header,
        text="PAINEL DE AUTOMAÇÃO",
        font=("Arial", 34, "bold"),
        text_color="#f1f5f9"
    ).pack(anchor="w")
    ctk.CTkLabel(
        header,
        text="Automatize processos, consulte dados e organize tarefas.",
        font=("Arial", 16),
        text_color="#94a3b8"
    ).pack(anchor="w", pady=(6, 0))
    resumo = ctk.CTkFrame(menu, corner_radius=24, fg_color="#111827")
    resumo.pack(fill="x", padx=36, pady=(8, 20))
    ctk.CTkLabel(
        resumo,
        text="✨ 6 módulos disponíveis • Feedback visual em tempo real • Interface profissional",
        font=("Arial", 14),
        text_color="#e2e8f0"
    ).pack(pady=14)
    frame_cards = ctk.CTkFrame(menu, fg_color="transparent")
    frame_cards.pack(pady=(0, 12))
    status_label = ctk.CTkLabel(
        menu,
        text="Selecione um módulo para começar.",
        font=("Arial", 15, "bold"),
        text_color="#93c5fd"
    )
    status_label.pack(pady=(8, 6))
    def animar_status_label():
        if "Selecione um módulo" in status_label.cget("text"):
            cor_atual = status_label.cget("text_color")
            nova_cor = "#bfdbfe" if cor_atual == "#93c5fd" else "#93c5fd"
            status_label.configure(text_color=nova_cor)
            menu.after(800, animar_status_label)
    menu.after(800, animar_status_label)
    # Layout 3x2
    cards = [
        ("🧮", "Calculadora GUI", "Operações matemáticas\ncom interface clássica.", abrir_calculadora),
        ("📧", "E-mail Profissional", "Envio de e-mails com layout moderno.", abrir_email),
        ("💵", "Cotação do Dia", "Consulta e gráfico do dólar/euro.", abrir_cambio),
        ("📊", "Planilha Excel", "Atualização automática de preços.", abrir_excel),
        ("🔒", "Login Seguro", "Gerencie acessos ao sistema.", lambda: status_label.configure(text="Login já está ativo.", text_color="#fca5a5")),
        ("❓", "Sobre", "Informações do projeto e equipe.", lambda: status_label.configure(text="Projeto Final Python 2026", text_color="#38bdf8")),
    ]
    for idx, (icone, titulo, desc, comando) in enumerate(cards):
        row = idx // 3
        col = idx % 3
        criar_card(frame_cards, icone, titulo, desc, comando, status_label).grid(row=row, column=col, padx=22, pady=18)
    rodape = ctk.CTkLabel(
        menu,
        text="Projeto Final Python • Gleydson Rodrigues",
        font=("Arial", 13),
        text_color="#94a3b8"
    )
    rodape.pack(side="bottom", pady=(0, 18))
    menu.mainloop()