import flet as ft
import math

def main(page: ft.Page):
    page.title = "🧮 Calculadora Avançada"
    page.theme_mode = "light"
    page.window_width = 400
    page.window_height = 600

    # Campo de exibição
    display = ft.TextField(
        value="",
        text_align="right",
        width=350,
        height=70,
        read_only=True,
        border_color="black",
        bgcolor="white",
        color="black",
        border_radius=10
    )

    # Função para atualizar o display
    def adicionar_valor(e):
        display.value += e.control.text
        page.update()

    # Função para limpar
    def limpar(e):
        display.value = ""
        page.update()

    # Função para calcular
    def calcular(e):
        try:
            expressao = display.value.replace("^", "**")
            resultado = eval(expressao)
            display.value = str(resultado)
        except ZeroDivisionError:
            display.value = "Erro: Divisão por zero"
        except Exception:
            display.value = "Erro de expressão"
        page.update()

    # Funções científicas
    def aplicar_funcao(func):
        try:
            valor = float(display.value)
            if func == "√":
                resultado = math.sqrt(valor)
            elif func == "sin":
                resultado = math.sin(math.radians(valor))
            elif func == "cos":
                resultado = math.cos(math.radians(valor))
            elif func == "tan":
                resultado = math.tan(math.radians(valor))
            elif func == "log":
                resultado = math.log10(valor)
            else:
                resultado = valor

            display.value = str(round(resultado, 6))
        except ValueError:
            display.value = "Erro matemático"
        except Exception:
            display.value = "Erro"
        page.update()

    # Layout dos botões
    botoes_basicos = [
        ["7", "8", "9", "/"],
        ["4", "5", "6", "*"],
        ["1", "2", "3", "-"],
        ["0", ".", "^", "+"]
    ]

    botoes_cientificos = [
        ["√", "sin", "cos", "tan", "log"]
    ]

    linhas_botoes = []

    # Adiciona botões científicos
    for linha in botoes_cientificos:
        botoes = []
        for texto in linha:
            botoes.append(
                ft.ElevatedButton(
                    text=texto,
                    on_click=lambda e, f=texto: aplicar_funcao(f),
                    width=65,
                    height=50
                )
            )
        linhas_botoes.append(ft.Row(botoes, alignment="center"))

    # Adiciona botões básicos
    for linha in botoes_basicos:
        botoes = []
        for texto in linha:
            botoes.append(
                ft.ElevatedButton(
                    text=texto,
                    on_click=adicionar_valor,
                    width=65,
                    height=50
                )
            )
        linhas_botoes.append(ft.Row(botoes, alignment="center"))

    # Linha final: limpar e igual
    linha_final = ft.Row(
        [
            ft.ElevatedButton("C", on_click=limpar, width=100, bgcolor="red", color="white"),
            ft.ElevatedButton("=", on_click=calcular, width=200, bgcolor="green", color="white")
        ],
        alignment="center"
    )

    # Monta a página
    page.add(
        ft.Column(
            [
                ft.Text(size=25, weight="bold"),
                display,
                *linhas_botoes,
                linha_final
            ],
            spacing=10,
            horizontal_alignment="center"
        )
    )

# Executar o app
ft.app(target=main)