from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=80, unique=True)

    class Meta:
        ordering = ["name"]
        verbose_name_plural = "categories"

    def __str__(self):
        return self.name

    @property
    def product_count(self):
        return self.product_set.count()


class Product(models.Model):
    name = models.CharField(max_length=140)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField(default=0)
    description = models.TextField(blank=True)
    active = models.BooleanField(default=True, help_text="Inactive products are hidden from the storefront.")

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name

    @property
    def price_display(self):
        return "₹%s" % f"{self.price:,.2f}"


class Order(models.Model):
    class Status(models.TextChoices):
        NEW = "NEW", "New"
        PACKED = "PACKED", "Packed"
        DELIVERED = "DELIVERED", "Delivered"

    customer_name = models.CharField(max_length=120)
    email = models.EmailField()
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.NEW)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at", "-pk"]

    def __str__(self):
        if not self.pk:
            return "New order"
        return "Order #%d - %s" % (self.pk, self.customer_name)

    @property
    def total(self):
        return self.product.price * self.quantity

    @property
    def total_display(self):
        return "₹%s" % f"{self.total:,.2f}"

    @property
    def created_at_display(self):
        return self.created_at.strftime("%Y-%m-%d %H:%M") if self.created_at else ""
