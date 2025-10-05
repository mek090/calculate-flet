import flet as ft
import math

def main(page: ft.Page):
    page.title = "Scientific Calculator"
    page.bgcolor = "#202020"
    page.window.width = 360
    page.window.height = 520
    page.padding = 10

    all_values = ""

    result_text = ft.Text(value="0", size=28, color="white", text_align="right")

    # ฟังก์ชันปุ่ม
    def entering_values(e):
        nonlocal all_values
        all_values += str(e.control.text)
        result_text.value = all_values
        page.update()

    def clear_all(e):
        nonlocal all_values
        all_values = ""
        result_text.value = "0"
        page.update()

    def clear_entry(e):
        nonlocal all_values
        all_values = ""
        result_text.value = "0"
        page.update()

    def delete_last(e):
        nonlocal all_values
        all_values = all_values[:-1]
        result_text.value = all_values if all_values else "0"
        page.update()

    def calculate(e):
        nonlocal all_values
        try:
            result_text.value = str(eval(all_values))
            all_values = result_text.value
        except:
            result_text.value = "Error"
            all_values = ""
        page.update()

    # -------- ฟังก์ชัน Scientific --------
    def reciprocal(e):
        nonlocal all_values
        try:
            val = float(all_values)
            result_text.value = str(1 / val)
            all_values = result_text.value
        except:
            result_text.value = "Error"
            all_values = ""
        page.update()

    def square(e):
        nonlocal all_values
        try:
            val = float(all_values)
            result_text.value = str(val ** 2)
            all_values = result_text.value
        except:
            result_text.value = "Error"
            all_values = ""
        page.update()

    def sqrt(e):
        nonlocal all_values
        try:
            val = float(all_values)
            result_text.value = str(math.sqrt(val))
            all_values = result_text.value
        except:
            result_text.value = "Error"
            all_values = ""
        page.update()

    def plus_minus(e):
        nonlocal all_values
        try:
            val = float(all_values)
            result_text.value = str(-val)
            all_values = result_text.value
        except:
            pass
        page.update()
    # ------------------------------------

    # Style ปุ่ม
    btn_style = dict(height=60, width=70, bgcolor="#2E2E2E", color="white")

    # Layout ปุ่มแบบในภาพ
    button_grid = [
        [("%", btn_style, entering_values), ("CE", btn_style, clear_entry), ("C", btn_style, clear_all), ("⌫", btn_style, delete_last)],
        [("1/x", btn_style, reciprocal), ("x²", btn_style, square), ("√x", btn_style, sqrt), ("÷", btn_style, entering_values)],
        [("7", btn_style, entering_values), ("8", btn_style, entering_values), ("9", btn_style, entering_values), ("×", btn_style, entering_values)],
        [("4", btn_style, entering_values), ("5", btn_style, entering_values), ("6", btn_style, entering_values), ("-", btn_style, entering_values)],
        [("1", btn_style, entering_values), ("2", btn_style, entering_values), ("3", btn_style, entering_values), ("+", btn_style, entering_values)],
        [("+/-", btn_style, plus_minus), ("0", btn_style, entering_values), (".", btn_style, entering_values), ("=", {**btn_style, "bgcolor": "#BB86FC"}, calculate)],
    ]

    # สร้างปุ่ม
    buttons = []
    for row in button_grid:
        row_controls = []
        for text, style, handler in row:
            btn = ft.ElevatedButton(
                text=text,
                on_click=handler,
                **style,
                style=ft.ButtonStyle(
                    shape=ft.RoundedRectangleBorder(radius=5),
                    padding=0,
                )
            )
            row_controls.append(btn)
        buttons.append(ft.Row(row_controls, spacing=5, alignment="center"))

    # UI
    page.add(
        ft.Column(
            [
                ft.Container(
                    content=result_text,
                    bgcolor="#1E1E1E",
                    padding=10,
                    border_radius=10,
                    height=70,
                    alignment=ft.alignment.center_right,
                ),
                ft.Column(buttons, spacing=5, alignment="center")
            ],
            spacing=5
        )
    )

ft.app(target=main)
