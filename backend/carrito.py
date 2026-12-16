from decimal import Decimal


def _validate_product_id(product_id: int) -> None:
    if type(product_id) is not int:
        raise ValueError("El identificador del producto debe ser un entero.")


def _find_product(catalog: list[dict], product_id: int) -> dict:
    _validate_product_id(product_id)
    for product in catalog:
        if type(product.get("id")) is int and product["id"] == product_id:
            return product
    raise ValueError("El producto no existe en el catálogo.")


def _get_valid_price(product: dict) -> Decimal:
    price_value = product.get("precio")
    if isinstance(price_value, bool) or not isinstance(
        price_value, (int, float, Decimal)
    ):
        raise ValueError("El precio del producto no es válido.")

    price = Decimal(str(price_value))
    if not price.is_finite() or price < 0:
        raise ValueError("El precio del producto no es válido.")
    return price


def get_cart_summary(cart: dict[int, int], catalog: list[dict]) -> dict:
    items = []
    item_count = 0
    total = Decimal("0")

    for product_id, quantity in cart.items():
        if type(quantity) is not int or quantity <= 0:
            raise ValueError("La cantidad del producto no es válida.")

        product = _find_product(catalog, product_id)
        unit_price = _get_valid_price(product)
        subtotal = unit_price * quantity
        items.append(
            {
                "id": product_id,
                "name": product["nombre"],
                "image": product["imagen"],
                "unit_price": unit_price,
                "quantity": quantity,
                "subtotal": subtotal,
            }
        )
        item_count += quantity
        total += subtotal

    return {"items": items, "item_count": item_count, "total": total}


def add_product_to_cart(
    cart: dict[int, int],
    catalog: list[dict],
    product_id: int,
    quantity: int = 1,
) -> dict:
    if type(quantity) is not int or quantity <= 0:
        raise ValueError("La cantidad debe ser un entero positivo.")

    product = _find_product(catalog, product_id)
    _get_valid_price(product)

    current_quantity = cart.get(product_id, 0)
    if type(current_quantity) is not int or current_quantity < 0:
        raise ValueError("La cantidad actual del producto no es válida.")
    cart[product_id] = current_quantity + quantity
    return get_cart_summary(cart, catalog)


def increase_product_quantity(
    cart: dict[int, int], catalog: list[dict], product_id: int
) -> dict:
    product = _find_product(catalog, product_id)
    _get_valid_price(product)
    quantity = cart.get(product_id)
    if type(quantity) is not int or quantity <= 0:
        raise ValueError("El producto no está en el carrito.")
    cart[product_id] = quantity + 1
    return get_cart_summary(cart, catalog)


def decrease_product_quantity(
    cart: dict[int, int], catalog: list[dict], product_id: int
) -> dict:
    product = _find_product(catalog, product_id)
    _get_valid_price(product)
    quantity = cart.get(product_id)
    if type(quantity) is not int or quantity <= 1:
        raise ValueError("La cantidad no puede ser menor que uno.")
    cart[product_id] = quantity - 1
    return get_cart_summary(cart, catalog)


def remove_product_from_cart(
    cart: dict[int, int], catalog: list[dict], product_id: int
) -> dict:
    _find_product(catalog, product_id)
    if product_id not in cart:
        raise ValueError("El producto no está en el carrito.")
    del cart[product_id]
    return get_cart_summary(cart, catalog)
