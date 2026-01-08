from django.test import TestCase
from django.urls import reverse
from .models import Order, Product
from django.contrib.auth.models import User, Permission





class OrderDetailViewTestCase(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.user = User.objects.create_user(username="bob_test", password="sdlakfgewdskgl")
        permission = Permission.objects.get(codename="view_order")
        cls.user.user_permissions.add(permission)



    @classmethod
    def tearDownClass(cls):
        cls.user.delete()


    def setUp(self):
        self.client.force_login(self.user)
        self.order = Order.objects.create(
            user=self.user,
            delivery_address='123 Test Street',
            promocode='SAVE10'
        )

    def tearDown(self):

        self.order.delete()



    def test_order_details(self):
        response = self.client.get(reverse('shopapp:order_detail', kwargs={'pk': self.order.pk}))
        self.assertContains(response, self.order.delivery_address)
        self.assertContains(response, self.order.promocode)
        self.assertEqual(response.context['order'].pk, self.order.pk)


class OrdersExportTestCase(TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.user = User.objects.create_user(
            username="bob_test",
            password="sdlakfgewdskgl",
            is_staff=True,
        )
        permission = Permission.objects.get(codename="view_order")
        cls.user.user_permissions.add(permission)

    @classmethod
    def tearDownClass(cls):
        cls.user.delete()
        super().tearDownClass()

    def setUp(self):
        self.client.force_login(self.user)

        # ✅ создаем продукты с обязательным created_by
        self.product1 = Product.objects.create(
            name="Product 1",
            price=100,
            created_by=self.user
        )
        self.product2 = Product.objects.create(
            name="Product 2",
            price=200,
            created_by=self.user
        )

        # создаем заказ и связываем с продуктами
        self.order = Order.objects.create(
            delivery_address="123 Baker Street",
            promocode="DISCOUNT10",
            user=self.user,
        )
        self.order.products.set([self.product1, self.product2])

    def test_orders_export_json(self):
        url = reverse('shopapp:order_list')
        response = self.client.get(url)


        self.assertEqual(response.status_code, 200)

        # Check that order info appears in the HTML
        self.assertContains(response, self.order.delivery_address)
        self.assertContains(response, self.order.promocode)
        self.assertContains(response, str(self.product1.id))
        self.assertContains(response, str(self.product2.id))


