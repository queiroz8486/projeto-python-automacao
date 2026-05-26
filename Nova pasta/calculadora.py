"""Calculadora GUI do projeto 3P GTI Automação.

Projeto: 3P GTI Automação
Objetivo: disponibilizar uma calculadora gráfica para operações básicas.
Autor: grupo do projeto final de Python
Dependências: customtkinter.
"""

import customtkinter as ctk

DIGITOS = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "C", "+"]
]


def abrir_calculadora():
    calc = ctk.CTkToplevel()
    calc.title("Calculadora GUI")
    calc.geometry("340x500")
    calc.resizable(False, False)
    calc.configure(fg_color="#18181b")
    calc.focus_force()

    display_var = ctk.StringVar(value="0")

    display = ctk.CTkEntry(
        calc,
        textvariable=display_var,
        font=("Consolas", 36, "bold"),
        width=300,
        height=70,
        corner_radius=16,
        justify="right",
        fg_color="#27272a",
        text_color="#a3e635"
    )
    display.place(x=20, y=30)

    resultado_var = ctk.StringVar(value="")
    resultado_label = ctk.CTkLabel(
        calc,
        textvariable=resultado_var,
        font=("Arial", 14, "bold"),
        text_color="#38bdf8"
    )
    resultado_label.place(x=20, y=105)

    def inserir(valor):
        atual = display_var.get()
        if atual == "0" and valor not in ["+", "-", "*", "/", "."]:
            display_var.set(valor)
        elif valor == "C":
            display_var.set("0")
            resultado_var.set("")
        else:
            if atual == "0" and valor == ".":
                display_var.set("0.")
            else:
                display_var.set(atual + valor)

    def calcular():
        expressao = display_var.get()
        try:
            res = eval(expressao)
            resultado_var.set(f"= {res}")
            display_var.set(str(res))
        except Exception:
            resultado_var.set("Expressão inválida")

    def tecla(event):
        char = event.char
        if char in "0123456789.+-*/":
            inserir(char)
        elif event.keysym == "Return":
            calcular()
        elif event.keysym in ("BackSpace", "Delete"):
            atual = display_var.get()
            if len(atual) > 1:
                display_var.set(atual[:-1])
            else:
                display_var.set("0")
        elif char.upper() == "C":
            inserir("C")

    y0 = 150
    for i, linha in enumerate(DIGITOS):
        for j, valor in enumerate(linha):
            btn = ctk.CTkButton(
                calc,
                text=valor,
                width=60,
                height=60,
                font=("Arial", 20, "bold"),
                fg_color="#18181b" if valor not in "+-*/" else "#2563eb",
                hover_color="#27272a" if valor not in "+-*/" else "#1d4ed8",
                text_color="#f1f5f9" if valor not in "+-*/" else "#fff",
                corner_radius=16,
                command=lambda v=valor: inserir(v) if v != "C" else inserir("C")
            )
            btn.place(x=20 + j*75, y=y0 + i*70)

    btn_igual = ctk.CTkButton(
        calc,
        text="=",
        width=255,
        height=60,
        font=("Arial", 22, "bold"),
        fg_color="#22d3ee",
        hover_color="#06b6d4",
        text_color="#18181b",
        corner_radius=16,
        command=calcular
    )
    btn_igual.place(x=20, y=440)

    calc.bind("<Key>", tecla)
    calc.bind("<Return>", lambda event: calcular())