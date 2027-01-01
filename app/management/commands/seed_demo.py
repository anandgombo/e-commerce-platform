from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Create the demo login and sample data (idempotent; runs on every deploy)."

    def handle(self, *args, **options):
        User = get_user_model()
        user, _ = User.objects.get_or_create(
            username="demo",
            defaults={"is_staff": True, "is_superuser": True, "first_name": "Demo", "email": "demo@example.com"},
        )
        user.set_password("Demo@2026")
        user.is_staff = True
        user.is_superuser = True
        user.save()
        self.seed()
        self.stdout.write("Demo login ready: demo / Demo@2026. Seed data present.")

    def seed(self):

        from decimal import Decimal

        from app import models
        if models.Category.objects.exists() or models.Product.objects.exists() or models.Order.objects.exists():
            return
        cats = {}
        for name in ["Electronics", "Home & Kitchen", "Books", "Fitness"]:
            cats[name] = models.Category.objects.create(name=name)
        products = [
            ("Wireless Mouse", "Electronics", "899.00", 45, "2.4 GHz wireless mouse with silent clicks."),
            ("USB-C Charger 65 W", "Electronics", "1799.00", 30, "GaN fast charger with one USB-C port."),
            ("Mechanical Keyboard", "Electronics", "3499.00", 18, "Tenkeyless keyboard with hot-swap switches."),
            ("Ceramic Mug 350 ml", "Home & Kitchen", "349.00", 70, "Microwave-safe stoneware mug."),
            ("French Press 600 ml", "Home & Kitchen", "1099.00", 25, "Glass French press with stainless filter."),
            ("Steel Water Bottle 1 L", "Home & Kitchen", "649.00", 60, "Double-wall insulated bottle."),
            ("Clean Code (Paperback)", "Books", "749.00", 20, "A handbook of agile software craftsmanship."),
            ("The Pragmatic Programmer", "Books", "899.00", 15, "Classic guide to pragmatic software development."),
            ("Resistance Band Set", "Fitness", "599.00", 40, "Five latex bands with carry pouch."),
            ("Yoga Mat 6 mm", "Fitness", "999.00", 22, "Non-slip textured mat with strap."),
        ]
        by_name = {}
        for name, cat, price, stock, desc in products:
            by_name[name] = models.Product.objects.create(
                name=name, category=cats[cat], price=Decimal(price), stock=stock, description=desc,
            )
        orders = [
            ("Rahul Sharma", "rahul.sharma@example.com", "Wireless Mouse", 2, "DELIVERED"),
            ("Sneha Iyer", "sneha.iyer@example.com", "French Press 600 ml", 1, "DELIVERED"),
            ("Karan Patel", "karan.patel@example.com", "Mechanical Keyboard", 1, "PACKED"),
            ("Meera Das", "meera.das@example.com", "Clean Code (Paperback)", 1, "NEW"),
            ("Vikram Singh", "vikram.singh@example.com", "Yoga Mat 6 mm", 1, "NEW"),
        ]
        for name, email, product, qty, status in orders:
            models.Order.objects.create(
                customer_name=name, email=email, product=by_name[product], quantity=qty, status=status,
            )
