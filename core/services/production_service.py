from core.models import Product, ProductRawMaterial
from django.db.models import Prefetch
from decimal import Decimal


def calculate_production_suggestion():
    production_result = []
    total_value = Decimal("0.00")

    products = Product.objects.all().order_by("-price").prefetch_related(
        Prefetch(
            "productrawmaterial_set",
            queryset=ProductRawMaterial.objects.select_related("raw_material")
        )
    )

    raw_material_stock = {}

    for product in products:
        max_producible = None

        for prm in product.productrawmaterial_set.all():
            raw_material = prm.raw_material

            if raw_material.id not in raw_material_stock:
                raw_material_stock[raw_material.id] = raw_material.stock_quantity

            available = raw_material_stock[raw_material.id]
            required = prm.quantity_required

            if required <= 0:
                continue

            producible = available // required

            max_producible = (
                producible if max_producible is None
                else min(max_producible, producible)
            )

        if not max_producible or max_producible <= 0:
            continue

        # Abate estoque virtual
        for prm in product.productrawmaterial_set.all():
            raw_material_stock[prm.raw_material.id] -= (
                prm.quantity_required * max_producible
            )

        product_total = Decimal(max_producible) * product.price

        production_result.append({
            "product_id": product.id,
            "product_name": product.name,
            "quantity": max_producible,
            "unit_price": float(product.price),
            "total_value": float(product_total)
        })

        total_value += product_total

    return {
        "products": production_result,
        "total_value": float(total_value)
    }
