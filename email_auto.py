"""Módulo de envio de e-mail do projeto 3P GTI Automação.

Projeto: 3P GTI Automação
Objetivo: enviar e-mails via SMTP.
Autor: grupo do projeto final de Python
Dependências: customtkinter, smtplib, os, email.message.
"""

import os
import smtplib
import customtkinter as ctk
from email.message import EmailMessage

EMAIL_REMETENTE = os.getenv("EMAIL_REMETENTE")
SENHA_EMAIL = os.getenv("SENHA_EMAIL")


def abrir_email():
    janela = ctk.CTkToplevel()
    janela.title("Envio Profissional de E-mail")
    janela.geometry("600x700")
    janela.resizable(False, False)
    janela.configure(fg_color="#18181b")
    janela.focus_force()

    conteudo = ctk.CTkFrame(janela, corner_radius=24, fg_color="#111827")
    conteudo.pack(fill="both", expand=True, padx=32, pady=32)

    avatar = ctk.CTkLabel(
        conteudo,
        text="✉️",
        font=("Arial", 60),
        text_color="#38bdf8"
    )
    avatar.pack(pady=(18, 0))

    ctk.CTkLabel(
        conteudo,
        text="Envio Profissional de E-mail",
        font=("Arial", 26, "bold"),
        text_color="#f1f5f9"
    ).pack(pady=(8, 2))

    ctk.CTkLabel(
        conteudo,
        text="Preencha os campos abaixo para enviar sua mensagem.",
        font=("Arial", 15),
        text_color="#94a3b8"
    ).pack(pady=(0, 18))

    status = ctk.CTkLabel(
        conteudo,
        text="Aguardando envio.",
        font=("Arial", 14, "bold"),
        text_color="#93c5fd"
    )
    status.pack(pady=(0, 10))

    frame_campos = ctk.CTkFrame(conteudo, fg_color="#18181b", corner_radius=16)
    frame_campos.pack(pady=8, padx=8, fill="x")

    ctk.CTkLabel(
        frame_campos,
        text="Destinatário:",
        font=("Arial", 15, "bold"),
        text_color="#38bdf8"
    ).pack(anchor="w", padx=12, pady=(12, 0))
    entrada_destinatario = ctk.CTkEntry(
        frame_campos,
        placeholder_text="E-mail do destinatário",
        width=480,
        height=44,
        corner_radius=12,
        font=("Arial", 15)
    )
    entrada_destinatario.pack(padx=12, pady=(0, 10))

    ctk.CTkLabel(
        frame_campos,
        text="Assunto:",
        font=("Arial", 15, "bold"),
        text_color="#38bdf8"
    ).pack(anchor="w", padx=12, pady=(0, 0))
    entrada_assunto = ctk.CTkEntry(
        frame_campos,
        placeholder_text="Assunto",
        width=480,
        height=44,
        corner_radius=12,
        font=("Arial", 15)
    )
    entrada_assunto.pack(padx=12, pady=(0, 10))

    ctk.CTkLabel(
        frame_campos,
        text="Mensagem:",
        font=("Arial", 15, "bold"),
        text_color="#38bdf8"
    ).pack(anchor="w", padx=12, pady=(0, 0))
    caixa_mensagem = ctk.CTkTextbox(
        frame_campos,
        width=480,
        height=140,
        corner_radius=12,
        font=("Arial", 15)
    )
    caixa_mensagem.pack(padx=12, pady=(0, 12))

    def enviar_email():
        destinatario = entrada_destinatario.get().strip()
        assunto = entrada_assunto.get().strip()
        mensagem = caixa_mensagem.get("1.0", "end").strip()

        if destinatario == "" or assunto == "" or mensagem == "":
            status.configure(text="Preencha todos os campos.", text_color="#fca5a5")
            return

        if not EMAIL_REMETENTE or not SENHA_EMAIL:
            status.configure(
                text="Configure as variáveis EMAIL_REMETENTE e SENHA_EMAIL.",
                text_color="#fca5a5"
            )
            return

        btn_enviar.configure(state="disabled")
        status.configure(text="Enviando e-mail...", text_color="#93c5fd")

        try:
            email = EmailMessage()
            email["From"] = EMAIL_REMETENTE
            email["To"] = destinatario
            email["Subject"] = assunto
            email.set_content(mensagem)

            with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
                smtp.login(EMAIL_REMETENTE, SENHA_EMAIL)
                smtp.send_message(email)

            status.configure(text="E-mail enviado com sucesso!", text_color="#86efac")
            caixa_mensagem.delete("1.0", "end")
        except smtplib.SMTPException:
            status.configure(text="Erro ao enviar o e-mail. Verifique as credenciais.", text_color="#fca5a5")
        except Exception:
            status.configure(text="Erro inesperado ao enviar o e-mail.", text_color="#fca5a5")
        finally:
            btn_enviar.configure(state="normal")

    btn_enviar = ctk.CTkButton(
        conteudo,
        text="ENVIAR E-MAIL",
        width=220,
        height=46,
        font=("Arial", 16, "bold"),
        command=enviar_email,
        fg_color="#2563eb",
        hover_color="#1d4ed8",
        corner_radius=14
    )
    btn_enviar.pack(pady=18)

    janela.bind("<Return>", lambda event: enviar_email())