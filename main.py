import flet as ft

from frontend.app import main


LOADER_LOGO_SIZE = 176
LOADER_BACKGROUND = "#0B1739"


def show_loader(page: ft.Page) -> None:
    page.title = "Techstore"
    page.bgcolor = LOADER_BACKGROUND
    page.padding = 0
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.add(
        ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=14,
            controls=[
                ft.Image(
                    src="techstore-loader.gif",
                    width=LOADER_LOGO_SIZE,
                    height=LOADER_LOGO_SIZE,
                    fit=ft.BoxFit.CONTAIN,
                    semantics_label="Techstore",
                ),
                ft.Text(
                    "techstore",
                    size=24,
                    weight=ft.FontWeight.BOLD,
                    color="#FFFFFF",
                ),
            ],
        )
    )
if __name__ == "__main__":

    ft.run(
        main,
        before_main=show_loader,
        view=ft.AppView.WEB_BROWSER,
        assets_dir="assets",
    )
