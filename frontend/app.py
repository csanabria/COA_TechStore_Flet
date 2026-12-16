from weakref import WeakKeyDictionary

import flet as ft

from backend.carrito import (
    add_product_to_cart,
    decrease_product_quantity,
    get_cart_summary,
    increase_product_quantity,
    remove_product_from_cart,
)
from backend.catalog import (
    CATEGORIES,
    PROMOTIONS,
    Category,
    search_catalog,
)
from frontend.catalogo import CATALOGO_PRODUCTOS

PRIMARY = "#4F46E5"
NAVY = "#0B1739"
PAGE_BG = "#F8FAFC"
CART_DIALOG_WIDTH = 520
CART_ITEMS_HEIGHT = 360
CART_EMPTY_STATE_HEIGHT = 64
TEXT = "#0F172A"
MUTED = "#64748B"
DARK_PAGE_BG = "#0B1220"
DARK_SURFACE = "#111827"
DARK_INPUT_SURFACE = "#1E293B"
DARK_CATEGORY_SURFACE = "#20233A"
DARK_BORDER = "#334155"
DARK_TEXT = "#F8FAFC"
DARK_SECONDARY_TEXT = "#B6C2D1"
DARK_NAV_TEXT = "#A6B4C7"
DARK_MUTED = "#9AAFC5"
DARK_TEXT_COLORS = {
    TEXT: DARK_TEXT,
    "#0F1E4A": "#D6DEE8",
    "#334155": DARK_SECONDARY_TEXT,
    "#475569": DARK_NAV_TEXT,
    MUTED: DARK_MUTED,
}
DARK_BORDER_COLORS = {
    "#F1F5F9": DARK_BORDER,
    "#E2E8F0": "#475569",
}
CATEGORY_ICONS = {
    "LAPTOP_MAC": ft.Icons.LAPTOP_MAC,
    "SMARTPHONE": ft.Icons.SMARTPHONE,
    "HEADPHONES": ft.Icons.HEADPHONES,
    "MEMORY": ft.Icons.MEMORY,
    "TABLET_MAC": ft.Icons.TABLET_MAC,
    "GAMEPAD": ft.Icons.GAMEPAD,
    "WATCH": ft.Icons.WATCH,
    "CAMERA_ALT": ft.Icons.CAMERA_ALT,
    "MONITOR": ft.Icons.MONITOR,
    "SD_STORAGE": ft.Icons.SD_STORAGE,
    "ROUTER": ft.Icons.ROUTER,
    "LIGHTBULB": ft.Icons.LIGHTBULB,
}


def get_products_by_category(catalog: list[dict], category_name: str | None = None) -> list[dict]:
    """Filtra productos del catálogo por categoría."""
    if category_name is None:
        return catalog
    return [product for product in catalog if product["categoria"] == category_name]


def get_featured_products(catalog: list[dict]) -> list[dict]:
    """Obtiene solo los productos destacados (destacado=True)."""
    return [product for product in catalog if product.get("destacado", False)]


def main(page: ft.Page) -> None:
    page.title = "Techstore | Tecnología que te lleva más lejos"
    page.bgcolor = PAGE_BG
    page.padding = 0
    page.theme_mode = ft.ThemeMode.LIGHT
    cart: dict[int, int] = {}
    dark_mode = False
    category_surface_colors = {category.surface for category in CATEGORIES}
    theme_original_styles = WeakKeyDictionary()
    cart_count_label = ft.Text(
        "0",
        size=10,
        color="#FFFFFF",
        weight=ft.FontWeight.BOLD,
    )
    cart_dialog_open = False

    def apply_theme_to_control(
        control: ft.Control,
        is_dark: bool,
        visited: set[int] | None = None,
    ) -> None:
        if visited is None:
            visited = set()
        if id(control) in visited:
            return
        visited.add(id(control))

        original_styles = theme_original_styles.setdefault(control, {})

        def update_property(name: str, dark_value) -> None:
            if not hasattr(control, name):
                return
            original_styles.setdefault(name, getattr(control, name))
            original_value = original_styles[name]
            value = dark_value(original_value) if is_dark else original_value
            if getattr(control, name) != value:
                setattr(control, name, value)

        def dark_background(color):
            if color == "#FFFFFF":
                return DARK_SURFACE
            if color == PAGE_BG:
                return DARK_INPUT_SURFACE
            if color in category_surface_colors:
                return DARK_CATEGORY_SURFACE
            return color

        def dark_text(color):
            return DARK_TEXT_COLORS.get(color, color)

        def dark_border_color(color):
            return DARK_BORDER_COLORS.get(color, color)

        def dark_border(border):
            if border is None:
                return None
            sides = {}
            for side_name in ("top", "right", "bottom", "left"):
                side = getattr(border, side_name)
                sides[side_name] = ft.BorderSide(
                    width=side.width,
                    color=dark_border_color(side.color),
                    stroke_align=side.stroke_align,
                    style=side.style,
                )
            return ft.Border(**sides)

        update_property("bgcolor", dark_background)
        update_property("color", dark_text)
        update_property("icon_color", dark_text)
        update_property("border_color", dark_border_color)
        update_property("border", dark_border)

        for collection_name in ("controls", "actions"):
            for child in getattr(control, collection_name, None) or []:
                if isinstance(child, ft.Control):
                    apply_theme_to_control(child, is_dark, visited)

        for child_name in ("content", "error_content", "title", "icon"):
            child = getattr(control, child_name, None)
            if isinstance(child, ft.Control):
                apply_theme_to_control(child, is_dark, visited)

    def show_message(message: str) -> None:
        page.show_dialog(
            ft.SnackBar(
                content=ft.Text(message, color="#FFFFFF"),
                bgcolor="#172554",
                duration=3000,
            )
        )

    def close_cart(_) -> None:
        nonlocal cart_dialog_open
        cart_dialog_open = False
        page.pop_dialog()

    def on_cart_dialog_dismiss(_) -> None:
        nonlocal cart_dialog_open
        cart_dialog_open = False

    cart_dialog = ft.AlertDialog(
        modal=True,
        title=ft.Text("Tu carrito", weight=ft.FontWeight.BOLD, color=TEXT),
        content=ft.Text("Tu carrito está vacío", color=MUTED),
        actions=[
            ft.TextButton(
                content="Cerrar",
                on_click=close_cart,
            )
        ],
        actions_alignment=ft.MainAxisAlignment.END,
        bgcolor="#FFFFFF",
        on_dismiss=on_cart_dialog_dismiss,
    )

    def cart_item_control(item: dict) -> ft.Container:
        return ft.Container(
            padding=10,
            bgcolor="#FFFFFF",
            border=ft.Border.all(1, "#F1F5F9"),
            border_radius=12,
            content=ft.Column(
                spacing=6,
                controls=[
                    ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[
                            ft.Column(
                                expand=True,
                                spacing=3,
                                controls=[
                                    ft.Text(
                                        item["name"],
                                        size=14,
                                        color=TEXT,
                                        weight=ft.FontWeight.BOLD,
                                        max_lines=2,
                                    ),
                                    ft.Text(
                                        f"Precio unitario: ${item['unit_price']:,.2f} MXN",
                                        size=12,
                                        color=MUTED,
                                    ),
                                    ft.Text(
                                        f"Subtotal: ${item['subtotal']:,.2f} MXN",
                                        size=12,
                                        color=TEXT,
                                        weight=ft.FontWeight.BOLD,
                                    ),
                                ],
                            ),
                            ft.IconButton(
                                icon=ft.Icons.DELETE_OUTLINE,
                                tooltip="Eliminar producto",
                                on_click=lambda _, product_id=item["id"]: remove_cart_item(
                                    product_id
                                ),
                            ),
                        ],
                    ),
                    ft.Row(
                        alignment=ft.MainAxisAlignment.END,
                        controls=[
                            ft.Text("Cantidad", size=12, color=MUTED),
                            ft.IconButton(
                                icon=ft.Icons.REMOVE,
                                tooltip="Disminuir cantidad",
                                disabled=item["quantity"] == 1,
                                on_click=lambda _, product_id=item["id"]: update_cart_quantity(
                                    product_id, increase=False
                                ),
                            ),
                            ft.Text(
                                str(item["quantity"]),
                                size=14,
                                color=TEXT,
                                weight=ft.FontWeight.BOLD,
                            ),
                            ft.IconButton(
                                icon=ft.Icons.ADD,
                                tooltip="Aumentar cantidad",
                                on_click=lambda _, product_id=item["id"]: update_cart_quantity(
                                    product_id, increase=True
                                ),
                            ),
                        ],
                    ),
                ],
            ),
        )

    def build_cart_content(summary: dict) -> ft.Container:
        items = summary["items"]
        item_controls = (
            [cart_item_control(item) for item in items]
            if items
            else [ft.Text("Tu carrito está vacío", size=14, color=MUTED)]
        )
        return ft.Container(
            width=CART_DIALOG_WIDTH,
            content=ft.Column(
                spacing=10,
                controls=[
                    ft.Column(
                        height=(
                            CART_ITEMS_HEIGHT
                            if items
                            else CART_EMPTY_STATE_HEIGHT
                        ),
                        spacing=10,
                        scroll=ft.ScrollMode.AUTO,
                        controls=item_controls,
                    ),
                    ft.Divider(),
                    ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[
                            ft.Text("Total", size=16, color=TEXT, weight=ft.FontWeight.BOLD),
                            ft.Text(
                                f"${summary['total']:,.2f} MXN",
                                size=16,
                                color=TEXT,
                                weight=ft.FontWeight.BOLD,
                            ),
                        ],
                    ),
                ],
            ),
        )

    def refresh_cart(summary: dict) -> None:
        cart_count_label.value = str(summary["item_count"])
        cart_dialog.content = build_cart_content(summary)
        apply_theme_to_control(cart_dialog.content, dark_mode)
        page.update()

    def open_cart(summary: dict | None = None) -> None:
        nonlocal cart_dialog_open
        current_summary = summary or get_cart_summary(cart, CATALOGO_PRODUCTOS)
        refresh_cart(current_summary)
        if not cart_dialog_open:
            page.show_dialog(cart_dialog)
            cart_dialog_open = True

    def update_cart_quantity(product_id: int, increase: bool) -> None:
        operation = (
            increase_product_quantity
            if increase
            else decrease_product_quantity
        )
        try:
            summary = operation(cart, CATALOGO_PRODUCTOS, product_id)
        except ValueError:
            show_message("No se pudo actualizar la cantidad del producto.")
            return
        refresh_cart(summary)

    def remove_cart_item(product_id: int) -> None:
        try:
            summary = remove_product_from_cart(cart, CATALOGO_PRODUCTOS, product_id)
        except ValueError:
            show_message("No se pudo eliminar el producto del carrito.")
            return
        refresh_cart(summary)

    def add_product_from_card(product_id: int) -> None:
        try:
            summary = add_product_to_cart(cart, CATALOGO_PRODUCTOS, product_id)
        except ValueError:
            show_message("No se pudo agregar el producto al carrito.")
            return
        open_cart(summary)

    search_field = ft.TextField(
        hint_text="Busca laptops, audífonos, accesorios...",
        prefix_icon=ft.Icons.SEARCH,
        border_radius=30,
        border_color="#E2E8F0",
        bgcolor="#F8FAFC",
        content_padding=ft.Padding.symmetric(horizontal=16, vertical=12),
        expand=True,
        on_submit=lambda _: search(),
    )

    def search() -> None:
        show_message(search_catalog(search_field.value or ""))

    def show_information(title: str, message: str) -> None:
        dialog = ft.AlertDialog(
            modal=True,
            title=ft.Text(title, weight=ft.FontWeight.BOLD, color=TEXT),
            content=ft.Text(message, color=MUTED),
            actions=[
                ft.TextButton(
                    content="Cerrar",
                    on_click=lambda _: page.pop_dialog(),
                )
            ],
            actions_alignment=ft.MainAxisAlignment.END,
            bgcolor="#FFFFFF",
        )
        apply_theme_to_control(dialog, dark_mode)
        page.show_dialog(dialog)

    def toggle_theme(_) -> None:
        nonlocal dark_mode
        dark_mode = not dark_mode
        page.theme_mode = ft.ThemeMode.DARK if dark_mode else ft.ThemeMode.LIGHT
        page.bgcolor = DARK_PAGE_BG if dark_mode else PAGE_BG

        visited: set[int] = set()
        controls = [
            *page.controls,
            *getattr(page, "overlay", []),
            cart_dialog,
        ]
        for control in controls:
            if isinstance(control, ft.Control):
                apply_theme_to_control(control, dark_mode, visited)

        theme_button.icon = (
            ft.Icons.LIGHT_MODE if dark_mode else ft.Icons.DARK_MODE
        )
        theme_button.tooltip = (
            "Activar modo claro" if dark_mode else "Activar modo oscuro"
        )
        page.update()

    # LOGOTIPO DE LA TIENDA - MODIFICACIÓN MANUAL:
    # Para cambiar el logotipo, reemplaza el contenido del Container (icono) por una imagen:
    # ft.Image(src="images/logo.svg", width=40, height=40) o cambia el texto "techstore".
    # El icono actual (ARROW_FORWARD_IOS) es un recurso gráfico de Flet; puede sustituirse por una imagen propia.
    logo = ft.Row(
        spacing=10,
        controls=[
            ft.Container(
                width=40,
                height=40,
                border_radius=12,
                bgcolor=PRIMARY,
                alignment=ft.Alignment.CENTER,
                content=ft.Icon(ft.Icons.ARROW_FORWARD_IOS, color="#FFFFFF", size=20),
            ),
            ft.Text("techstore", size=22, weight=ft.FontWeight.BOLD, color=TEXT),
        ],
    )

    search_bar = ft.Row(
        spacing=8,
        controls=[
            search_field,
            ft.FilledButton(
                content="Buscar",
                icon=ft.Icons.SEARCH,
                bgcolor=PRIMARY,
                color="#FFFFFF",
                on_click=lambda _: search(),
            ),
        ],
    )

    theme_button = ft.IconButton(
        icon=ft.Icons.DARK_MODE,
        tooltip="Activar modo oscuro",
        on_click=toggle_theme,
    )

    account_button = ft.TextButton(
        content=ft.Row(
            spacing=8,
            controls=[
                ft.Icon(ft.Icons.PERSON_OUTLINE, color="#334155", size=22),
                ft.Column(
                    spacing=0,
                    controls=[
                        ft.Text("Mi cuenta", size=12, weight=ft.FontWeight.BOLD, color=TEXT),
                        ft.Text("Ingresar", size=11, color="#94A3B8"),
                    ],
                ),
            ],
        ),
        on_click=lambda _: show_information(
            "Mi cuenta",
            "La sección de cuenta estará disponible próximamente.",
        ),
    )
    cart_button = ft.TextButton(
        content=ft.Row(
            spacing=8,
            controls=[
                ft.Icon(ft.Icons.SHOPPING_CART_OUTLINED, color="#334155", size=22),
                ft.Column(
                    spacing=0,
                    controls=[
                        ft.Row(
                            spacing=4,
                            controls=[
                                ft.Text("Carrito", size=12, weight=ft.FontWeight.BOLD, color=TEXT),
                                ft.Container(
                                    width=17,
                                    height=17,
                                    border_radius=20,
                                    bgcolor=PRIMARY,
                                    alignment=ft.Alignment.CENTER,
                                    content=cart_count_label,
                                ),
                            ],
                        ),
                        ft.Text("Tu compra", size=11, color="#94A3B8"),
                    ],
                ),
            ],
        ),
        on_click=lambda _: open_cart(),
    )

    header = ft.Container(
        bgcolor="#FFFFFF",
        border=ft.Border.only(bottom=ft.BorderSide(1, "#F1F5F9")),
        padding=ft.Padding.symmetric(horizontal=24, vertical=16),
        content=ft.ResponsiveRow(
            columns=12,
            spacing=16,
            run_spacing=12,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Container(content=logo, col={"xs": 12, "md": 3}),
                ft.Container(content=search_bar, col={"xs": 12, "md": 6}),
                ft.Container(
                    content=ft.Row(
                        alignment=ft.MainAxisAlignment.END,
                        spacing=12,
                        controls=[account_button, theme_button, cart_button],
                    ),
                    col={"xs": 12, "md": 3},
                ),
            ],
        ),
    )

    nav_items: dict[str, ft.TextButton] = {}

    def set_active_navigation(name: str | None) -> None:
        for item_name, button in nav_items.items():
            label = button.content
            if isinstance(label, ft.Text):
                is_active = item_name == name
                light_color = PRIMARY if is_active else "#475569"
                label.color = (
                    PRIMARY if is_active else DARK_NAV_TEXT
                ) if dark_mode else light_color
                label.weight = ft.FontWeight.BOLD if is_active else ft.FontWeight.NORMAL
                if label in theme_original_styles:
                    theme_original_styles[label]["color"] = light_color

    def select_nav(name: str) -> None:
        if name == "Inicio":
            select_category(None)
            return
        if name in {category.name for category in CATEGORIES}:
            select_category(name)
            return
        set_active_navigation(name)
        page.update()
        show_message(f"Mostrando la sección {name}.")

    nav_names = ["Inicio", "Laptops", "Celulares", "Audio", "Accesorios", "Ofertas"]
    nav_controls: list[ft.Control] = []
    for name in nav_names:
        label = ft.Text(
            name,
            size=13,
            color=PRIMARY if name == "Inicio" else "#475569",
            weight=ft.FontWeight.BOLD if name == "Inicio" else ft.FontWeight.NORMAL,
        )
        button = ft.TextButton(
            content=label,
            on_click=lambda _, selected=name: select_nav(selected),
        )
        nav_items[name] = button
        nav_controls.append(button)

    navigation = ft.Container(
        bgcolor="#FFFFFF",
        border=ft.Border.only(bottom=ft.BorderSide(1, "#F1F5F9")),
        padding=ft.Padding.symmetric(horizontal=24, vertical=4),
        content=ft.Row(
            controls=nav_controls,
            spacing=4,
            wrap=True,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
    )

    hero_tag = ft.Text(
        PROMOTIONS[2].tag,
        size=11,
        color="#C7D2FE",
        weight=ft.FontWeight.BOLD,
    )
    hero_title = ft.Text(
        PROMOTIONS[2].title,
        size=40,
        color="#FFFFFF",
        weight=ft.FontWeight.BOLD,
        max_lines=2,
    )
    hero_description = ft.Text(
        PROMOTIONS[2].description,
        size=15,
        color="#CBD5E1",
        max_lines=3,
    )
    hero_badge = ft.Text(
        PROMOTIONS[2].badge,
        size=12,
        color=PRIMARY,
        weight=ft.FontWeight.BOLD,
    )
    slide_dots: list[ft.IconButton] = []

    # BANNER PRINCIPAL (HERO) - MODIFICACIÓN MANUAL:
    # Los textos del banner (tag, title, description, badge) provienen de PROMOTIONS en backend/catalog.py.
    # Para cambiar la imagen del banner (actualmente laptop_illustration con icono AUTO_AWESOME),
    # reemplaza laptop_illustration por: ft.Image(src="images/banner_hero.svg", width=320, height=205, fit=ft.BoxFit.COVER, border_radius=18)
    # Los iconos de navegación del carrusel (slide_dots) usan ft.Icons.CIRCLE de Flet.

    def set_slide(index: int) -> None:
        slide = PROMOTIONS[index]
        hero_tag.value = slide.tag
        hero_title.value = slide.title
        hero_description.value = slide.description
        hero_badge.value = slide.badge
        for dot_index, dot in enumerate(slide_dots):
            dot.icon_color = "#FFFFFF" if dot_index == index else "#7182B0"
            dot.icon_size = 12 if dot_index == index else 9
        page.update()

    for index in range(len(PROMOTIONS)):
        slide_dots.append(
            ft.IconButton(
                icon=ft.Icons.CIRCLE,
                icon_size=12 if index == 2 else 9,
                icon_color="#FFFFFF" if index == 2 else "#7182B0",
                tooltip=f"Mostrar promoción {index + 1}",
                on_click=lambda _, selected=index: set_slide(selected),
            )
        )

    # ILUSTRACIÓN DEL BANNER - MODIFICACIÓN MANUAL:
    # Actualmente usa un icono de Flet (AUTO_AWESOME) dentro de contenedores decorativos.
    # Para reemplazar por una imagen real: ft.Image(src="images/banner_hero.svg", width=320, height=205, fit=ft.BoxFit.COVER, border_radius=18)
    laptop_illustration = ft.Column(
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=0,
        controls=[
            ft.Container(
                width=320,
                height=205,
                padding=10,
                bgcolor="#0A132E",
                border=ft.Border.all(2, "#5967A3"),
                border_radius=18,
                content=ft.Container(
                    alignment=ft.Alignment.CENTER,
                    border_radius=10,
                    bgcolor="#16275A",
                    content=ft.Icon(
                        ft.Icons.AUTO_AWESOME,
                        size=74,
                        color="#A5B4FC",
                    ),
                ),
            ),
            ft.Container(
                width=350,
                height=14,
                bgcolor="#AAB6C7",
                border_radius=ft.BorderRadius.only(bottom_left=12, bottom_right=12),
            ),
        ],
    )

    hero_content = ft.ResponsiveRow(
        columns=12,
        spacing=24,
        run_spacing=24,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Container(
                col={"xs": 12, "lg": 6},
                content=ft.Column(
                    spacing=18,
                    controls=[
                        ft.Container(
                            padding=ft.Padding.symmetric(horizontal=14, vertical=8),
                            border_radius=20,
                            bgcolor="#26366C",
                            content=hero_tag,
                        ),
                        hero_title,
                        hero_description,
                        ft.Row(
                            wrap=True,
                            spacing=12,
                            controls=[
                                ft.FilledButton(
                                    content="Explorar ofertas",
                                    icon=ft.Icons.ARROW_FORWARD,
                                    bgcolor="#FFFFFF",
                                    color="#0F1E4A",
                                    on_click=lambda _: show_message(
                                        "Explora nuestras categorías y promociones."
                                    ),
                                ),
                                ft.TextButton(
                                    content="Ver condiciones",
                                    style=ft.ButtonStyle(color="#CBD5E1"),
                                    on_click=lambda _: show_information(
                                        "Condiciones de la promoción",
                                        "Promoción válida en productos seleccionados hasta agotar existencias. "
                                        "Consulta disponibilidad y condiciones antes de comprar.",
                                    ),
                                ),
                            ],
                        ),
                    ],
                ),
            ),
            ft.Container(
                col={"xs": 12, "lg": 6},
                content=ft.Column(
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=18,
                    controls=[
                        ft.Container(
                            alignment=ft.Alignment.CENTER_RIGHT,
                            content=ft.Container(
                                padding=12,
                                border_radius=16,
                                bgcolor="#FFFFFF",
                                content=ft.Row(
                                    spacing=10,
                                    controls=[
                                        ft.Icon(
                                            ft.Icons.LOCAL_OFFER_OUTLINED,
                                            color=PRIMARY,
                                            size=22,
                                        ),
                                        ft.Column(
                                            spacing=2,
                                            controls=[
                                                ft.Text(
                                                    "OFERTAS",
                                                    size=10,
                                                    color="#94A3B8",
                                                    weight=ft.FontWeight.BOLD,
                                                ),
                                                hero_badge,
                                            ],
                                        ),
                                    ],
                                ),
                            ),
                        ),
                        laptop_illustration,
                        ft.Row(
                            controls=slide_dots,
                            alignment=ft.MainAxisAlignment.END,
                            spacing=0,
                        ),
                    ],
                ),
            ),
        ],
    )

    hero = ft.Container(
        padding=ft.Padding.symmetric(horizontal=40, vertical=38),
        border_radius=26,
        gradient=ft.LinearGradient(
            begin=ft.Alignment.CENTER_LEFT,
            end=ft.Alignment.CENTER_RIGHT,
            colors=["#0F1E4A", "#172B66", "#264396"],
        ),
        shadow=ft.BoxShadow(
            blur_radius=22,
            spread_radius=1,
            color="#3326478B",
            offset=ft.Offset(0, 8),
        ),
        content=hero_content,
    )

    def category_card(category: Category) -> ft.Container:
        # IMÁGENES DE CATEGORÍAS - MODIFICACIÓN MANUAL:
        # Las imágenes se cargan desde assets/categories/{category.image_name} (PNG).
        # El fallback usa iconos de Flet (CATEGORY_ICONS) si la imagen no carga.
        # Para cambiar la imagen de una categoría, edita category.image_name en backend/catalog.py
        # o reemplaza el archivo en assets/categories/. Para usar imagen en lugar de icono
        # como fallback, reemplaza el error_content por ft.Image(...).
        return ft.Container(
            width=276,
            padding=10,
            bgcolor="#FFFFFF",
            border=ft.Border.all(1, "#F1F5F9"),
            border_radius=18,
            ink=True,
            on_click=lambda _: select_category(category.name),
            content=ft.Column(
                spacing=10,
                controls=[
                    ft.Image(
                        src=f"categories/{category.image_name}",
                        width=254,
                        height=148,
                        fit=ft.BoxFit.COVER,
                        border_radius=14,
                        semantics_label=f"Imagen de la categoría {category.name}",
                        error_content=ft.Container(
                            width=254,
                            height=148,
                            border_radius=14,
                            bgcolor=category.surface,
                            alignment=ft.Alignment.CENTER,
                            content=ft.Icon(
                                CATEGORY_ICONS[category.icon_name],
                                color=category.accent,
                                size=54,
                            ),
                        ),
                    ),
                    ft.Row(
                        spacing=8,
                        controls=[
                            ft.Column(
                                expand=True,
                                spacing=3,
                                controls=[
                                    ft.Text(
                                        category.name,
                                        size=14,
                                        weight=ft.FontWeight.BOLD,
                                        color=TEXT,
                                    ),
                                    ft.Text(
                                        category.subtitle,
                                        size=12,
                                        color="#94A3B8",
                                    ),
                                ],
                            ),
                            ft.Icon(
                                ft.Icons.ARROW_FORWARD_IOS,
                                size=14,
                                color="#CBD5E1",
                            ),
                        ],
                    ),
                ],
            ),
        )

    category_cards = [
        category_card(category)
        for category in CATEGORIES
    ]

    category_carousel = ft.Row(
        controls=category_cards,
        spacing=14,
        wrap=False,
        scroll=ft.ScrollMode.AUTO,
    )

    async def scroll_categories(delta: int) -> None:
        await category_carousel.scroll_to(delta=delta, duration=350)

    async def scroll_to_previous_categories(_) -> None:
        await scroll_categories(-290)

    async def scroll_to_next_categories(_) -> None:
        await scroll_categories(290)

    categories_by_name = {category.name: category for category in CATEGORIES}

    def product_card(product: dict) -> ft.Container:
        # TARJETAS DE PRODUCTO - MODIFICACIÓN MANUAL:
        # Los datos del producto provienen de CATALOGO_PRODUCTOS en frontend/catalogo.py.
        # Para cambiar nombre, categoría, descripción, precio, imagen: edita el diccionario en catalogo.py.
        # Las imágenes se cargan desde assets/{product["imagen"]} (SVG/JPG/PNG/WebP).
        # El fallback usa iconos de Flet por categoría si la imagen no carga.
        # Para cambiar el fallback a una imagen genérica, reemplaza error_content por ft.Image(src="images/placeholder.svg", ...).
        category = categories_by_name.get(product["categoria"])
        image_src = product["imagen"]
        fallback_icon = CATEGORY_ICONS.get(category.icon_name, ft.Icons.IMAGE) if category else ft.Icons.IMAGE
        fallback_color = category.accent if category else PRIMARY
        fallback_bg = category.surface if category else "#EEF2FF"
        card = ft.Container(
            col={"xs": 12, "sm": 6, "lg": 3},
            padding=12,
            bgcolor="#FFFFFF",
            border=ft.Border.all(1, "#F1F5F9"),
            border_radius=18,
            content=ft.Column(
                spacing=9,
                controls=[
                    ft.Image(
                        src=image_src,
                        width=240,
                        height=132,
                        fit=ft.BoxFit.COVER,
                        border_radius=12,
                        semantics_label=f"Imagen referencial de {product['nombre']}",
                        error_content=ft.Container(
                            width=240,
                            height=132,
                            border_radius=12,
                            bgcolor=fallback_bg,
                            alignment=ft.Alignment.CENTER,
                            content=ft.Icon(
                                fallback_icon,
                                color=fallback_color,
                                size=48,
                            ),
                        ),
                    ),
                    ft.Text(
                        product["categoria"].upper(),
                        size=11,
                        color=category.accent if category else PRIMARY,
                        weight=ft.FontWeight.BOLD,
                    ),
                    ft.Text(
                        product["nombre"],
                        size=15,
                        color=TEXT,
                        weight=ft.FontWeight.BOLD,
                        max_lines=2,
                    ),
                    ft.Text(
                        product["descripcion"],
                        size=12,
                        color=MUTED,
                        max_lines=2,
                    ),
                    ft.Text(
                        f"${product['precio']:,.0f} MXN",
                        size=18,
                        color=TEXT,
                        weight=ft.FontWeight.BOLD,
                    ),
                    ft.FilledButton(
                        content="Agregar al carrito",
                        icon=ft.Icons.ADD_SHOPPING_CART,
                        bgcolor=PRIMARY,
                        color="#FFFFFF",
                        on_click=lambda _, product_id=product["id"]: add_product_from_card(
                            product_id
                        ),
                    ),
                ],
            ),
        )
        if dark_mode:
            apply_theme_to_control(card, True)
        return card

    featured_products = get_featured_products(CATALOGO_PRODUCTOS)
    product_cards = [
        product_card(product)
        for product in featured_products
    ]
    product_grid = ft.ResponsiveRow(
        columns=12,
        spacing=16,
        run_spacing=16,
        controls=product_cards,
    )
    product_section_title = ft.Text(
        "Productos destacados",
        size=24,
        weight=ft.FontWeight.BOLD,
        color=TEXT,
    )
    product_count_label = ft.Text(
        f"Explora {len(featured_products)} productos destacados",
        size=14,
        color="#94A3B8",
    )
    all_products_grid = ft.ResponsiveRow(
        columns=12,
        spacing=16,
        run_spacing=16,
        controls=[
            product_card(product)
            for product in CATALOGO_PRODUCTOS
        ],
    )
    all_products_content = (
        all_products_grid
        if CATALOGO_PRODUCTOS
        else ft.Text(
            "El catálogo está vacío por el momento.",
            size=14,
            color="#94A3B8",
        )
    )
    all_products_section = ft.Column(
        spacing=18,
        controls=[
            ft.Column(
                spacing=4,
                controls=[
                    ft.Text(
                        "Todos los productos",
                        size=24,
                        weight=ft.FontWeight.BOLD,
                        color=TEXT,
                    ),
                    ft.Text(
                        f"{len(CATALOGO_PRODUCTOS)} productos en el catálogo",
                        size=14,
                        color="#94A3B8",
                    ),
                ],
            ),
            all_products_content,
        ],
    )

    def select_category(category_name: str | None) -> None:
        products = get_products_by_category(CATALOGO_PRODUCTOS, category_name)
        product_grid.controls = [
            product_card(product)
            for product in products
        ]
        if category_name is None:
            product_section_title.value = "Productos destacados"
            product_count_label.value = f"Explora {len(products)} productos de tecnología"
            set_active_navigation("Inicio")
        else:
            product_section_title.value = f"Productos de {category_name}"
            product_count_label.value = f"{len(products)} productos encontrados"
            set_active_navigation(
                category_name if category_name in nav_items else None
            )
        page.update()
        if category_name is not None:
            show_message(
                f"Mostrando {len(products)} productos de {category_name}."
            )

    main_content = ft.Container(
        expand=True,
        alignment=ft.Alignment.TOP_CENTER,
        content=ft.Container(
            expand=True,
            max_width=1200,
            padding=ft.Padding.symmetric(horizontal=24, vertical=30),
            content=ft.Column(
                spacing=34,
                controls=[
                    hero,
                    ft.Column(
                        spacing=18,
                        controls=[
                            ft.ResponsiveRow(
                                columns=12,
                                spacing=12,
                                run_spacing=8,
                                vertical_alignment=ft.CrossAxisAlignment.END,
                                controls=[
                                    ft.Container(
                                        col={"xs": 12, "sm": 8},
                                        content=ft.Column(
                                            spacing=4,
                                            controls=[
                                                ft.Text(
                                                    "Compra por categoría",
                                                    size=24,
                                                    weight=ft.FontWeight.BOLD,
                                                    color=TEXT,
                                                ),
                                                ft.Text(
                                                    "Encuentra rápido lo que estás buscando",
                                                    size=14,
                                                    color="#94A3B8",
                                                ),
                                            ],
                                        ),
                                    ),
                                    ft.Container(
                                        col={"xs": 12, "sm": 4},
                                        content=ft.Row(
                                            alignment=ft.MainAxisAlignment.END,
                                            controls=[
                                                ft.IconButton(
                                                    icon=ft.Icons.ARROW_BACK,
                                                    tooltip="Categorías anteriores",
                                                    on_click=scroll_to_previous_categories,
                                                ),
                                                ft.IconButton(
                                                    icon=ft.Icons.ARROW_FORWARD,
                                                    tooltip="Más categorías",
                                                    on_click=scroll_to_next_categories,
                                                ),
                                            ],
                                        ),
                                    ),
                                ],
                            ),
                            category_carousel,
                        ],
                    ),
                    ft.Column(
                        spacing=18,
                        controls=[
                            ft.Column(
                                spacing=4,
                                controls=[
                                    product_section_title,
                                    product_count_label,
                                ],
                            ),
                            product_grid,
                        ],
                    ),
                    all_products_section,
                ],
            ),
        ),
    )

    page.add(
        ft.Column(
            expand=True,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            spacing=0,
            scroll=ft.ScrollMode.AUTO,
            controls=[
                ft.Container(
                    padding=ft.Padding.symmetric(horizontal=20, vertical=9),
                    bgcolor=NAVY,
                    content=ft.Row(
                        alignment=ft.MainAxisAlignment.CENTER,
                        wrap=True,
                        spacing=28,
                        controls=[
                            ft.Row(
                                spacing=8,
                                controls=[
                                    ft.Icon(
                                        ft.Icons.LOCAL_SHIPPING_OUTLINED,
                                        color="#CBD5E1",
                                        size=16,
                                    ),
                                    ft.Text(
                                        "Envío gratis en compras mayores a $1,500",
                                        size=12,
                                        color="#FFFFFF",
                                    ),
                                ],
                            ),
                            ft.Row(
                                spacing=8,
                                controls=[
                                    ft.Icon(
                                        ft.Icons.SHIELD_OUTLINED,
                                        color="#CBD5E1",
                                        size=15,
                                    ),
                                    ft.Text(
                                        "Compra segura · Garantía oficial",
                                        size=12,
                                        color="#CBD5E1",
                                    ),
                                ],
                            ),
                        ],
                    ),
                ),
                header,
                navigation,
                main_content,
            ],
        )
    )
