import flet as ft


def create_logo_mark(size: int) -> ft.Image:
    return ft.Image(
        src="techstore-logo.png",
        width=size,
        height=size,
        fit=ft.BoxFit.CONTAIN,
        semantics_label="Techstore",
    )
