import flet as ft

from backend.catalog import (
    CATEGORIES,
    PRODUCTS,
    PROMOTIONS,
    Category,
    Product,
    get_cart_item_count,
    get_products_by_category,
    search_catalog,
)

PRIMARY = "#4F46E5"
NAVY = "#0B1739"
PAGE_BG = "#F8FAFC"
TEXT = "#0F172A"
MUTED = "#64748B"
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


def main(page: ft.Page) -> None:
    page.title = "Techstore | Tecnología que te lleva más lejos"
    page.bgcolor = PAGE_BG
    page.padding = 0
    page.theme_mode = ft.ThemeMode.LIGHT
    cart_count = get_cart_item_count()

    def show_message(message: str) -> None:
        page.show_dialog(
            ft.SnackBar(
                content=ft.Text(message, color="#FFFFFF"),
                bgcolor="#172554",
                duration=3000,
            )
        )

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
        page.show_dialog(dialog)

    def open_cart() -> None:
        show_information(
            "Tu carrito",
            f"Tienes {cart_count} productos en tu carrito. Inicia sesión para continuar con tu compra.",
        )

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
                                    content=ft.Text(
                                        str(cart_count),
                                        size=10,
                                        color="#FFFFFF",
                                        weight=ft.FontWeight.BOLD,
                                    ),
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
                        controls=[account_button, cart_button],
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
                label.color = PRIMARY if is_active else "#475569"
                label.weight = ft.FontWeight.BOLD if is_active else ft.FontWeight.NORMAL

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

    def product_card(product: Product) -> ft.Container:
        category = categories_by_name[product.category]
        return ft.Container(
            col={"xs": 12, "sm": 6, "lg": 3},
            padding=12,
            bgcolor="#FFFFFF",
            border=ft.Border.all(1, "#F1F5F9"),
            border_radius=18,
            content=ft.Column(
                spacing=9,
                controls=[
                    ft.Image(
                        src=f"categories/{product.image_name}",
                        width=240,
                        height=132,
                        fit=ft.BoxFit.COVER,
                        border_radius=12,
                        semantics_label=f"Imagen referencial de {product.name}",
                        error_content=ft.Container(
                            width=240,
                            height=132,
                            border_radius=12,
                            bgcolor=category.surface,
                            alignment=ft.Alignment.CENTER,
                            content=ft.Icon(
                                CATEGORY_ICONS[category.icon_name],
                                color=category.accent,
                                size=48,
                            ),
                        ),
                    ),
                    ft.Text(
                        product.category.upper(),
                        size=11,
                        color=category.accent,
                        weight=ft.FontWeight.BOLD,
                    ),
                    ft.Text(
                        product.name,
                        size=15,
                        color=TEXT,
                        weight=ft.FontWeight.BOLD,
                        max_lines=2,
                    ),
                    ft.Text(
                        product.description,
                        size=12,
                        color=MUTED,
                        max_lines=2,
                    ),
                    ft.Text(
                        f"${product.price_mxn:,.0f} MXN",
                        size=18,
                        color=TEXT,
                        weight=ft.FontWeight.BOLD,
                    ),
                ],
            ),
        )

    product_cards = [
        product_card(product)
        for product in PRODUCTS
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
        f"Explora {len(PRODUCTS)} productos de tecnología",
        size=14,
        color="#94A3B8",
    )

    def select_category(category_name: str | None) -> None:
        products = get_products_by_category(category_name)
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
                ],
            ),
        ),
    )

    page.add(
        ft.Column(
            expand=True,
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
