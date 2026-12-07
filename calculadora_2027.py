#!/usr/bin/env python3
"""Calculadora com interface gráfica em Tkinter."""

import tkinter as tk
from tkinter import messagebox


class Calculadora:
    def __init__(self, janela):
        self.janela = janela
        self.janela.title("Calculadora 2027")
        self.janela.geometry("340x500")
        self.janela.resizable(False, False)
        self.janela.configure(bg="#1e1e2e")

        self.expressao = ""
        self.criar_visores()
        self.criar_botoes()

    def criar_visores(self):
        self.visor_expressao = tk.Entry(
            self.janela,
            font=("Arial", 16),
            justify="right",
            bd=0,
            bg="#2a2a3c",
            fg="#ffffff"
        )
        self.visor_expressao.pack(fill="both", ipadx=8, ipady=12, padx=12, pady=(12, 0))

        self.visor_resultado = tk.Label(
            self.janela,
            text="0",
            font=("Arial", 28, "bold"),
            anchor="e",
            bg="#2a2a3c",
            fg="#a6e3a1"
        )
        self.visor_resultado.pack(fill="both", ipadx=8, ipady=10, padx=12, pady=(0, 12))

    def criar_botoes(self):
        botoes = [
            ["C", "⌫", "%", "/"],
            ["7", "8", "9", "*"],
            ["4", "5", "6", "-"],
            ["1", "2", "3", "+"],
            ["√", "0", ".", "="]
        ]

        frame = tk.Frame(self.janela, bg="#1e1e2e")
        frame.pack(fill="both", expand=True, padx=12, pady=12)

        for linha, valores in enumerate(botoes):
            frame.grid_rowconfigure(linha, weight=1)

            for coluna, texto in enumerate(valores):
                frame.grid_columnconfigure(coluna, weight=1)

                cor = (
                    "#f38ba8" if texto == "C"
                    else "#89b4fa" if texto == "="
                    else "#45475a"
                )

                botao = tk.Button(
                    frame,
                    text=texto,
                    font=("Arial", 18, "bold"),
                    bg=cor,
                    fg="#ffffff",
                    activebackground="#585b70",
                    activeforeground="#ffffff",
                    bd=0,
                    command=lambda t=texto: self.clique(t)
                )
                botao.grid(row=linha, column=coluna, sticky="nsew", padx=4, pady=4)

    def clique(self, texto):
        if texto == "C":
            self.expressao = ""
            self.visor_expressao.delete(0, tk.END)
            self.visor_resultado.config(text="0")

        elif texto == "⌫":
            self.expressao = self.expressao[:-1]
            self.atualizar_expressao()

        elif texto == "=":
            self.calcular()

        elif texto == "√":
            self.expressao += "math.sqrt("
            self.atualizar_expressao()

        else:
            self.expressao += texto
            self.atualizar_expressao()

    def atualizar_expressao(self):
        self.visor_expressao.delete(0, tk.END)
        self.visor_expressao.insert(0, self.expressao)

    def calcular(self):
        try:
            if not self.expressao:
                return

            resultado = eval(
                self.expressao,
                {"__builtins__": {}},
                {"math": __import__("math")}
            )

            if isinstance(resultado, float) and resultado.is_integer():
                resultado = int(resultado)

            self.visor_resultado.config(text=str(resultado))
            self.expressao = str(resultado)
            self.atualizar_expressao()

        except ZeroDivisionError:
            self.mostrar_erro("Não é possível dividir por zero.")
        except SyntaxError:
            self.mostrar_erro("Expressão inválida.")
        except Exception:
            self.mostrar_erro("Erro no cálculo.")

    def mostrar_erro(self, mensagem):
        self.visor_resultado.config(text="Erro")
        messagebox.showerror("Erro", mensagem)
        self.expressao = ""
        self.atualizar_expressao()


if __name__ == "__main__":
    janela = tk.Tk()
    app = Calculadora(janela)
    janela.mainloop()