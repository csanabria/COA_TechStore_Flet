import flet as ft

from frontend.app import main


if __name__ == "__main__":

    ft.run(main, view=ft.AppView.WEB_BROWSER, assets_dir="assets")
