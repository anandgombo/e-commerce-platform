from . import models
from .testkit import BaseAppTests


class EcommerceTests(BaseAppTests):
    def test_create_order_and_total(self):
        self.login()
        product = models.Product.objects.get(name="Wireless Mouse")
        response = self.client.post("/orders/new/", {
            "customer_name": "Test Buyer", "email": "buyer@example.com",
            "product": product.pk, "quantity": 3, "status": "NEW",
        })
        self.assertEqual(response.status_code, 302)
        order = models.Order.objects.order_by("-pk").first()
        self.assertEqual(order.total, product.price * 3)
        self.assertEqual(order.total_display, "₹2,697.00")

    def test_invalid_email_is_rejected(self):
        self.login()
        product = models.Product.objects.first()
        response = self.client.post("/orders/new/", {
            "customer_name": "Bad Email", "email": "not-an-email",
            "product": product.pk, "quantity": 1, "status": "NEW",
        })
        self.assertEqual(response.status_code, 200)
        self.assertFalse(models.Order.objects.filter(customer_name="Bad Email").exists())

    def test_category_product_count_and_unique_name(self):
        category = models.Category.objects.get(name="Books")
        self.assertEqual(category.product_count, 2)
        self.login()
        response = self.client.post("/categories/new/", {"name": "Books"})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "already exists")

    def test_product_crud(self):
        self.login()
        category = models.Category.objects.get(name="Fitness")
        response = self.client.post("/products/new/", {
            "name": "Jump Rope", "category": category.pk, "price": "399.00",
            "stock": 12, "description": "Adjustable skipping rope.", "active": "on",
        })
        self.assertEqual(response.status_code, 302)
        product = models.Product.objects.get(name="Jump Rope")
        self.assertEqual(product.price_display, "₹399.00")
        self.assertTrue(product.active)
