from decimal import Decimal

from django.contrib.auth.decorators import login_required
from django.db.models import F, Sum
from django.shortcuts import render

from . import models


@login_required
def dashboard(request):
    order_value = models.Order.objects.aggregate(
        total=Sum(F("product__price") * F("quantity"))
    )["total"] or Decimal("0")
    stats = [
        {"label": "Active products", "value": models.Product.objects.filter(active=True).count(), "hint": "Visible in the storefront"},
        {"label": "Units in stock", "value": models.Product.objects.aggregate(s=Sum("stock"))["s"] or 0, "hint": "Across all products"},
        {"label": "Orders", "value": models.Order.objects.count(), "hint": "New, packed and delivered"},
        {"label": "Order value", "value": "₹%s" % f"{order_value:,.2f}", "hint": "Sum of all order totals"},
    ]
    recent = models.Order.objects.select_related("product")[:5]
    return render(request, "dashboard.html", {
        "stats": stats,
        "extra_template": "app/recent_orders.html",
        "recent_orders": recent,
    })


def extra_urls():
    return []
