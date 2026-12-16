# Catálogo temporal de productos de Techstore.
# MODIFICACIÓN MANUAL: Edita esta lista para cambiar nombre, categoría, descripción,
# precio, precio_anterior, descuento, etiqueta, estado destacado e imagen de cada producto.
# Las imágenes se encuentran en assets/images/. Para reemplazar una imagen SVG por JPG/PNG/WebP,
# cambia solo la ruta en el campo "imagen" (ej: "images/laptop_asus.jpg").
# Estructura de cada producto:
#   - id: identificador único (entero)
#   - nombre: nombre del producto (string)
#   - categoria: categoría existente (Laptops, Celulares, Audio, Accesorios, Tablets, Smartwatches, etc.)
#   - descripcion: descripción breve (string)
#   - precio: precio actual en MXN (entero)
#   - precio_anterior: precio anterior para mostrar descuento o None (entero o None)
#   - descuento: porcentaje de descuento o None (entero o None)
#   - etiqueta: etiqueta comercial ("Nuevo", "Oferta", "Top") o None (string o None)
#   - destacado: True para mostrar en página principal, False para solo en categoría (bool)
#   - imagen: ruta relativa desde assets/ (ej: "images/laptop_asus.svg")

CATALOGO_PRODUCTOS = [
    {
        "id": 1,
        "nombre": "Laptop Asus ZenBook 14",
        "categoria": "Laptops",
        "descripcion": "Ultradelgada con procesador de última generación y batería para todo el día.",
        "precio": 18999,
        "precio_anterior": 21999,
        "descuento": 14,
        "etiqueta": "Nuevo",
        "destacado": True,
        "imagen": "images/laptop_asus.svg",
    },
    {
        "id": 2,
        "nombre": "Smartphone Galaxy S24",
        "categoria": "Celulares",
        "descripcion": "Pantalla AMOLED, cámara de 50 MP y batería de larga duración.",
        "precio": 14999,
        "precio_anterior": 16999,
        "descuento": 12,
        "etiqueta": "Oferta",
        "destacado": True,
        "imagen": "images/smartphone_galaxy.svg",
    },
    {
        "id": 3,
        "nombre": "Audífonos Sony WH-1000XM5",
        "categoria": "Audio",
        "descripcion": "Cancelación activa de ruido y sonido de alta fidelidad.",
        "precio": 6999,
        "precio_anterior": 7999,
        "descuento": 13,
        "etiqueta": "Top",
        "destacado": True,
        "imagen": "images/audifonos_sony.svg",
    },
    {
        "id": 4,
        "nombre": "Mouse Logitech MX Master 3S",
        "categoria": "Accesorios",
        "descripcion": "Ergonómico, silencioso y con conexión multipunto.",
        "precio": 1899,
        "precio_anterior": None,
        "descuento": None,
        "etiqueta": None,
        "destacado": True,
        "imagen": "images/mouse_logitech.svg",
    },
    {
        "id": 5,
        "nombre": "Tablet iPad Air 11",
        "categoria": "Tablets",
        "descripcion": "Ligera, potente y con pantalla Liquid Retina.",
        "precio": 13999,
        "precio_anterior": 15999,
        "descuento": 13,
        "etiqueta": "Nuevo",
        "destacado": True,
        "imagen": "images/tablet_ipad.svg",
    },
    {
        "id": 6,
        "nombre": "Laptop HP Pavilion 15",
        "categoria": "Laptops",
        "descripcion": "Equilibrio entre rendimiento y precio para el día a día.",
        "precio": 12999,
        "precio_anterior": None,
        "descuento": None,
        "etiqueta": None,
        "destacado": False,
        "imagen": "images/laptop_hp.svg",
    },
    {
        "id": 7,
        "nombre": "Smartphone iPhone 15",
        "categoria": "Celulares",
        "descripcion": "Chip A16 Bionic y sistema de cámaras avanzado.",
        "precio": 17999,
        "precio_anterior": 19999,
        "descuento": 10,
        "etiqueta": "Oferta",
        "destacado": False,
        "imagen": "images/smartphone_iphone.svg",
    },
    {
        "id": 8,
        "nombre": "Bocina JBL Flip 6",
        "categoria": "Audio",
        "descripcion": "Sonido potente, resistente al agua y batería de 12 horas.",
        "precio": 2499,
        "precio_anterior": 2999,
        "descuento": 17,
        "etiqueta": None,
        "destacado": False,
        "imagen": "images/bocina_jbl.svg",
    },
    {
        "id": 9,
        "nombre": "Teclado Mecánico Keychron K2",
        "categoria": "Accesorios",
        "descripcion": "Switches intercambiables y conexión Bluetooth.",
        "precio": 1599,
        "precio_anterior": None,
        "descuento": None,
        "etiqueta": None,
        "destacado": False,
        "imagen": "images/teclado_keychron.svg",
    },
    {
        "id": 10,
        "nombre": "Smartwatch Apple Watch SE",
        "categoria": "Smartwatches",
        "descripcion": "Seguimiento de actividad y notificaciones en tu muñeca.",
        "precio": 5499,
        "precio_anterior": 5999,
        "descuento": 8,
        "etiqueta": "Top",
        "destacado": False,
        "imagen": "images/smartwatch_apple.svg",
    },
]
