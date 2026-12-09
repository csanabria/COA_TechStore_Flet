from dataclasses import dataclass


@dataclass(frozen=True)
class Promotion:
    tag: str
    title: str
    description: str
    badge: str


@dataclass(frozen=True)
class Category:
    name: str
    subtitle: str
    image_name: str
    icon_name: str
    accent: str
    surface: str


@dataclass(frozen=True)
class Product:
    name: str
    category: str
    description: str
    price_mxn: int
    image_name: str


PROMOTIONS = (
    Promotion(
        tag="LANZAMIENTOS · NUEVA GENERACIÓN",
        title="Potencia sin límites\npara tu trabajo.",
        description=(
            "Descubre laptops ultradelgadas con procesadores de última "
            "generación y batería para todo el día."
        ),
        badge="12 MSI sin interés",
    ),
    Promotion(
        tag="SONIDO INMERSIVO · AUDIO PRO",
        title="Escucha cada nota\ncon claridad total.",
        description=(
            "Audífonos con cancelación activa de ruido y bocinas portátiles "
            "con hasta 30% de descuento."
        ),
        badge="Hasta 30% OFF",
    ),
    Promotion(
        tag="TECH DAYS · EDICIÓN ESPECIAL",
        title="Tecnología que\nte lleva más lejos.",
        description=(
            "Estrena eso que quieres. Hoy es el mejor momento: hasta 40% de "
            "descuento en tecnología seleccionada."
        ),
        badge="Hasta 40% OFF",
    ),
)

CATEGORIES = (
    Category(
        "Laptops",
        "Potencia para cada día",
        "laptops.png",
        "LAPTOP_MAC",
        "#4F46E5",
        "#EEF2FF",
    ),
    Category(
        "Celulares",
        "Conectados contigo",
        "phones.png",
        "SMARTPHONE",
        "#0284C7",
        "#F0F9FF",
    ),
    Category(
        "Audio",
        "Escucha cada detalle",
        "headphones.png",
        "HEADPHONES",
        "#D97706",
        "#FFFBEB",
    ),
    Category(
        "Accesorios",
        "Los complementos ideales",
        "accessories.png",
        "MEMORY",
        "#059669",
        "#ECFDF5",
    ),
    Category(
        "Tablets",
        "Tu entretenimiento en grande",
        "tablets.png",
        "TABLET_MAC",
        "#0891B2",
        "#ECFEFF",
    ),
    Category(
        "Gaming",
        "Juega a tu manera",
        "gaming.png",
        "GAMEPAD",
        "#DB2777",
        "#FDF2F8",
    ),
    Category(
        "Smartwatches",
        "Tecnología en tu muñeca",
        "smartwatches.png",
        "WATCH",
        "#7C3AED",
        "#F5F3FF",
    ),
    Category(
        "Cámaras",
        "Captura cada momento",
        "cameras.png",
        "CAMERA_ALT",
        "#EA580C",
        "#FFF7ED",
    ),
    Category(
        "Monitores",
        "Más espacio para tus ideas",
        "monitors.png",
        "MONITOR",
        "#0F766E",
        "#F0FDFA",
    ),
    Category(
        "Componentes PC",
        "Arma tu próximo equipo",
        "pc-components.png",
        "MEMORY",
        "#4F46E5",
        "#EEF2FF",
    ),
    Category(
        "Almacenamiento",
        "Guarda más y más rápido",
        "storage.png",
        "SD_STORAGE",
        "#0369A1",
        "#F0F9FF",
    ),
    Category(
        "Redes",
        "Conexión para todo tu hogar",
        "networking.png",
        "ROUTER",
        "#15803D",
        "#F0FDF4",
    ),
    Category(
        "Hogar inteligente",
        "Tecnología que simplifica tu día",
        "smart-home.png",
        "LIGHTBULB",
        "#CA8A04",
        "#FEFCE8",
    ),
)

PRODUCTS = (
    Product(
        "AeroBook 14",
        "Laptops",
        "Laptop ligera con pantalla Full HD y 16 GB de memoria.",
        18999,
        "laptops.png",
    ),
    Product(
        "CreatorBook 16",
        "Laptops",
        "Pantalla amplia y rendimiento para proyectos exigentes.",
        27499,
        "laptops.png",
    ),
    Product(
        "Nova X 256 GB",
        "Celulares",
        "Smartphone con cámara de alta resolución y 256 GB.",
        16999,
        "phones.png",
    ),
    Product(
        "Nova Lite 128 GB",
        "Celulares",
        "Pantalla brillante, batería de larga duración y 128 GB.",
        8499,
        "phones.png",
    ),
    Product(
        "Audífonos Noise Pro",
        "Audio",
        "Audífonos inalámbricos con cancelación de ruido.",
        3499,
        "headphones.png",
    ),
    Product(
        "Bocina portátil Pulse",
        "Audio",
        "Bocina compacta con sonido envolvente para llevar.",
        1899,
        "headphones.png",
    ),
    Product(
        "Teclado mecánico RGB",
        "Accesorios",
        "Teclado mecánico compacto con iluminación personalizable.",
        1599,
        "accessories.png",
    ),
    Product(
        "Mouse inalámbrico Ergo",
        "Accesorios",
        "Mouse ergonómico inalámbrico con sensor de precisión.",
        849,
        "accessories.png",
    ),
    Product(
        "Tablet Air 11",
        "Tablets",
        "Tablet de 11 pulgadas para estudiar y disfrutar contenido.",
        8999,
        "tablets.png",
    ),
    Product(
        "Tablet Mini 8",
        "Tablets",
        "Diseño portátil con pantalla nítida y respuesta rápida.",
        6499,
        "tablets.png",
    ),
    Product(
        "Control inalámbrico",
        "Gaming",
        "Control ergonómico compatible con PC y consola.",
        1499,
        "gaming.png",
    ),
    Product(
        "Consola portátil PlayGo",
        "Gaming",
        "Juega tus títulos favoritos donde quieras.",
        9999,
        "gaming.png",
    ),
    Product(
        "Smartwatch Active",
        "Smartwatches",
        "Reloj inteligente con seguimiento de actividad diaria.",
        3999,
        "smartwatches.png",
    ),
    Product(
        "Smartwatch Sport",
        "Smartwatches",
        "Diseño deportivo con notificaciones y monitoreo de salud.",
        5499,
        "smartwatches.png",
    ),
    Product(
        "Cámara Mirrorless 24 MP",
        "Cámaras",
        "Cámara compacta con sensor de 24 megapíxeles.",
        19999,
        "cameras.png",
    ),
    Product(
        "Monitor 27 pulgadas 4K",
        "Monitores",
        "Monitor 4K con colores precisos para trabajo y contenido.",
        7499,
        "monitors.png",
    ),
    Product(
        "Tarjeta gráfica Gaming 12 GB",
        "Componentes PC",
        "Gráficos fluidos para juegos y creación de contenido.",
        12999,
        "pc-components.png",
    ),
    Product(
        "SSD NVMe 1 TB",
        "Almacenamiento",
        "Unidad de estado sólido rápida con capacidad de 1 TB.",
        1699,
        "storage.png",
    ),
    Product(
        "Router Wi-Fi 6",
        "Redes",
        "Conexión estable para varios dispositivos en casa.",
        2299,
        "networking.png",
    ),
    Product(
        "Foco inteligente Wi-Fi",
        "Hogar inteligente",
        "Controla la iluminación de tu hogar desde el celular.",
        299,
        "smart-home.png",
    ),
)

SAMPLE_CART_ITEM_COUNT = 2


def search_catalog(query: str) -> str:
    normalized_query = query.strip()
    if not normalized_query:
        return "Escribe qué producto estás buscando."
    return f'Buscando "{normalized_query}" en Techstore...'


def get_products_by_category(category_name: str | None = None) -> tuple[Product, ...]:
    if category_name is None:
        return PRODUCTS
    return tuple(product for product in PRODUCTS if product.category == category_name)


def get_cart_item_count() -> int:
    return SAMPLE_CART_ITEM_COUNT
