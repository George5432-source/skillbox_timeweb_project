from django.core.management import BaseCommand
from django.contrib.auth.models import User
from ...models import Product, Order
import random


class Command(BaseCommand):
    help = "Creates sample users, products, and orders for testing."

    def handle(self, *args, **options):
        # --- 1. Create users ---
        users = []
        for i in range(1, 5):  # 4 users
            user, created = User.objects.get_or_create(
                username=f"user{i}",
                defaults={
                    "email": f"user{i}@example.com",
                    "is_staff": True if i == 1 else False,  # make first one staff
                },
            )
            if created:
                user.set_password("password123")
                user.save()
            users.append(user)

        self.stdout.write(self.style.SUCCESS("✅ Created users"))

        # --- 2. Create products ---
        products = []
        for i in range(1, 5):  # 4 products
            product, _ = Product.objects.get_or_create(
                name=f"Product {i}",
                defaults={
                    "description": f"Description for Product {i}",
                    "price": 100 * i,
                    "discount": 10 * (i - 1),
                    "created_by": random.choice(users),
                },
            )
            products.append(product)

        self.stdout.write(self.style.SUCCESS("✅ Created products"))

        # --- 3. Create orders ---
        for i in range(1, 6):  # 5 orders
            order = Order.objects.create(
                delivery_address=f"Address #{i}, Baker Street",
                promocode=f"PROMO{i}",
                user=random.choice(users),
            )

            # Assign 1–3 random products to each order
            order.products.set(random.sample(products, k=random.randint(1, 3)))

        self.stdout.write(self.style.SUCCESS("✅ Created 5 orders"))
        self.stdout.write(self.style.SUCCESS("🎉 Test data creation complete!"))
