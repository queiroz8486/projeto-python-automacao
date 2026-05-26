"""Módulo de cotação do projeto 3P GTI Automação.

Projeto: 3P GTI Automação
Objetivo: consultar a cotação do dólar e euro em tempo real.
Autor: grupo do projeto final de Python
Dependências: customtkinter, requests, datetime, matplotlib.
"""

import customtkinter as ctk
import requests
from datetime import datetime, timedelta
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt


def abrir_cambio():
    janela = ctk.CTkToplevel()
    janela.title("Cotação do Dia")
    janela.geometry("900x600")
    janela.resizable(False, False)
    janela.configure(fg_color="#020617")
    janela.focus_force()

    conteudo = ctk.CTkFrame(janela, corner_radius=24, fg_color="#111827")
    conteudo.pack(fill="both", expand=True, padx=24, pady=24)

    ctk.CTkLabel(
        conteudo,
        text="💵 Cotação do Dia",
        font=("Arial", 28, "bold")
    ).pack(pady=(24, 6))

    ctk.CTkLabel(
        conteudo,
        text="Consulta em tempo real do dólar e euro com gráfico de variação.",
        font=("Arial", 15),
        text_color="#94a3b8"
    ).pack()

    status = ctk.CTkLabel(
        conteudo,
        text="Pronto para consultar.",
        font=("Arial", 14, "bold"),
        text_color="#93c5fd"
    )
    status.pack(pady=(14, 8))

    resultado = ctk.CTkLabel(
        conteudo,
        text="Aguardando consulta...",
        font=("Arial", 21, "bold"),
        justify="center",
        wraplength=580
    )
    resultado.pack(pady=10)

    frame_grafico = ctk.CTkFrame(conteudo, fg_color="#18181b", corner_radius=16)
    frame_grafico.pack(pady=10, padx=10, fill="both", expand=False)

    def consultar_cotacao():
        status.configure(text="Consultando API...", text_color="#93c5fd")
        btn_consultar.configure(state="disabled")
        try:
            resposta = requests.get(
                "https://economia.awesomeapi.com.br/json/last/USD-BRL,EUR-BRL",
                timeout=10
            )
            dados = resposta.json()
            dolar = float(dados["USDBRL"]["bid"])
            euro = float(dados["EURBRL"]["bid"])
            horario = datetime.now().strftime("%H:%M:%S")
            resultado.configure(
                text=(
                    f"💵 Dólar: R$ {dolar:.2f}\n\n"
                    f"💶 Euro: R$ {euro:.2f}\n\n"
                    f"🕒 Consulta realizada em:\n{horario}"
                ),
                text_color="#86efac"
            )
            status.configure(text="Cotação atualizada com sucesso.", text_color="#86efac")
            plotar_grafico()
        except requests.RequestException:
            resultado.configure(text="Erro de conexão com a internet.", text_color="#fca5a5")
            status.configure(text="Falha ao consultar a API.", text_color="#fca5a5")
        except (KeyError, ValueError):
            resultado.configure(text="Resposta inválida da API.", text_color="#fca5a5")
            status.configure(text="Erro ao processar os dados.", text_color="#fca5a5")
        finally:
            btn_consultar.configure(state="normal")

    def plotar_grafico():
        # Busca últimos 7 dias
        hoje = datetime.now()
        datas = [(hoje - timedelta(days=i)).strftime("%d/%m") for i in range(6, -1, -1)]
        dolar_vals = []
        euro_vals = []
        for i in range(6, -1, -1):
            dia = (hoje - timedelta(days=i)).strftime("%Y%m%d")
            try:
                r = requests.get(f"https://economia.awesomeapi.com.br/json/daily/USD-BRL/1?start_date={dia}&end_date={dia}", timeout=5)
                data = r.json()
                dolar_vals.append(float(data[0]["bid"]))
            except:
                dolar_vals.append(None)
            try:
                r = requests.get(f"https://economia.awesomeapi.com.br/json/daily/EUR-BRL/1?start_date={dia}&end_date={dia}", timeout=5)
                data = r.json()
                euro_vals.append(float(data[0]["bid"]))
            except:
                euro_vals.append(None)
        plt.clf()
        fig, ax = plt.subplots(figsize=(6, 2.5), dpi=100)
        ax.plot(datas, dolar_vals, marker="o", color="#38bdf8", label="Dólar")
        ax.plot(datas, euro_vals, marker="o", color="#fbbf24", label="Euro")
        ax.set_title("Variação dos últimos 7 dias", fontsize=12)
        ax.set_ylabel("R$", fontsize=10)
        ax.legend()
        ax.grid(True, linestyle=":", alpha=0.4)
        fig.tight_layout()
        for widget in frame_grafico.winfo_children():
            widget.destroy()
        canvas = FigureCanvasTkAgg(fig, master=frame_grafico)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

    btn_consultar = ctk.CTkButton(
        conteudo,
        text="CONSULTAR COTAÇÃO",
        width=280,
        height=48,
        font=("Arial", 16, "bold"),
        command=consultar_cotacao,
        fg_color="#2563eb",
        hover_color="#1d4ed8",
        corner_radius=16
    )
    btn_consultar.pack(pady=20)

    janela.bind("<Return>", lambda event: consultar_cotacao())