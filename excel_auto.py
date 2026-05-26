"""Módulo de atualização de planilha Excel do projeto 3P GTI Automação.

Projeto: 3P GTI Automação
Objetivo: abrir uma planilha Excel e aplicar atualização percentual nos preços.
Autor: grupo do projeto final de Python
Dependências: customtkinter, tkinter.filedialog, openpyxl, os.
"""

import customtkinter as ctk
from tkinter import filedialog, messagebox
from openpyxl import load_workbook
import os


def abrir_excel():
    janela = ctk.CTkToplevel()
    janela.title("Planilha Excel - Atualização Profissional")
    janela.geometry("900x720")
    janela.resizable(False, False)
    janela.configure(fg_color="#18181b")
    janela.focus_force()

    conteudo = ctk.CTkFrame(janela, corner_radius=24, fg_color="#111827")
    conteudo.pack(fill="both", expand=True, padx=32, pady=32)

    ctk.CTkLabel(
        conteudo,
        text="📊 Atualização de Preços",
        font=("Arial", 28, "bold"),
        text_color="#f1f5f9"
    ).pack(pady=(22, 6))

    ctk.CTkLabel(
        conteudo,
        text="Selecione uma planilha e aplique um percentual de aumento.",
        font=("Arial", 15),
        text_color="#94a3b8"
    ).pack()

    caminho_arquivo = ""
    status = ctk.CTkLabel(
        conteudo,
        text="Nenhum arquivo selecionado.",
        font=("Arial", 14, "bold"),
        text_color="#93c5fd"
    )
    status.pack(pady=(14, 10))

    def selecionar_planilha():
        nonlocal caminho_arquivo
        caminho_arquivo = filedialog.askopenfilename(
            title="Selecionar Planilha",
            filetypes=[("Arquivos Excel", "*.xlsx")]
        )
        if caminho_arquivo:
            status.configure(text=f"Arquivo selecionado: {caminho_arquivo}", text_color="#86efac")

    btn_arquivo = ctk.CTkButton(
        conteudo,
        text="SELECIONAR PLANILHA",
        width=280,
        height=48,
        font=("Arial", 16, "bold"),
        command=selecionar_planilha,
        fg_color="#2563eb",
        hover_color="#1d4ed8",
        corner_radius=16
    )
    btn_arquivo.pack(pady=10)

    entrada_percentual = ctk.CTkEntry(
        conteudo,
        placeholder_text="Percentual de aumento (%)",
        width=360,
        height=46,
        corner_radius=16,
        font=("Arial", 15)
    )
    entrada_percentual.pack(pady=12)

    resultado = ctk.CTkLabel(
        conteudo,
        text="Aguardando ação.",
        font=("Arial", 14, "bold"),
        text_color="#93c5fd"
    )
    resultado.pack(pady=8)

    caixa_resumo = ctk.CTkTextbox(
        conteudo,
        width=700,
        height=220,
        corner_radius=16,
        font=("Consolas", 13)
    )
    caixa_resumo.pack(pady=12)

    def abrir_arquivo(path):
        try:
            os.startfile(path)
        except Exception:
            messagebox.showerror("Erro", "Não foi possível abrir o arquivo.")

    def atualizar_precos():
        if caminho_arquivo == "":
            resultado.configure(text="Selecione uma planilha antes de atualizar.", text_color="#fca5a5")
            return
        percentual_texto = entrada_percentual.get().strip()
        if percentual_texto == "":
            resultado.configure(text="Digite o percentual de aumento.", text_color="#fca5a5")
            return
        try:
            percentual = float(percentual_texto)
        except ValueError:
            resultado.configure(text="O percentual deve ser um número válido.", text_color="#fca5a5")
            return
        try:
            workbook = load_workbook(caminho_arquivo)
            planilha = workbook.active
            if planilha.max_row < 2:
                raise ValueError("A planilha está vazia.")
            resumo = []
            for linha in range(2, planilha.max_row + 1):
                produto = planilha[f"A{linha}"].value
                preco_antigo = planilha[f"B{linha}"].value
                if produto is None or preco_antigo is None:
                    raise ValueError(f"Linhas inválidas na linha {linha}.")
                preco_antigo = float(preco_antigo)
                preco_novo = round(preco_antigo + (preco_antigo * percentual / 100), 2)
                planilha[f"B{linha}"] = preco_novo
                resumo.append(
                    f"Produto: {produto}\n"
                    f"Preço antigo: R$ {preco_antigo:.2f}\n"
                    f"Preço novo: R$ {preco_novo:.2f}\n"
                    f"---------------------------\n"
                )
            novo_arquivo = caminho_arquivo.replace(".xlsx", "_atualizado.xlsx")
            workbook.save(novo_arquivo)
            caixa_resumo.delete("1.0", "end")
            caixa_resumo.insert("end", "".join(resumo))
            resultado.configure(
                text=f"Atualização concluída! Nova planilha salva em:\n{novo_arquivo}",
                text_color="#86efac"
            )
            status.configure(text="Atualização finalizada com sucesso.", text_color="#86efac")
            btn_abrir.configure(state="normal")
            btn_abrir.novo_arquivo = novo_arquivo
        except ValueError as erro:
            resultado.configure(text=f"Erro: {erro}", text_color="#fca5a5")
        except Exception:
            resultado.configure(text="Erro ao atualizar a planilha.", text_color="#fca5a5")

    btn_atualizar = ctk.CTkButton(
        conteudo,
        text="ATUALIZAR PREÇOS",
        width=280,
        height=48,
        font=("Arial", 16, "bold"),
        command=atualizar_precos,
        fg_color="#2563eb",
        hover_color="#1d4ed8",
        corner_radius=16
    )
    btn_atualizar.pack(pady=14)

    btn_abrir = ctk.CTkButton(
        conteudo,
        text="ABRIR PLANILHA ATUALIZADA",
        width=280,
        height=44,
        font=("Arial", 15, "bold"),
        fg_color="#38bdf8",
        hover_color="#0ea5e9",
        corner_radius=14,
        state="disabled",
        command=lambda: abrir_arquivo(getattr(btn_abrir, 'novo_arquivo', None))
    )
    btn_abrir.pack(pady=8)

    janela.bind("<Return>", lambda event: atualizar_precos())