from django.test import TestCase
from .models import MenuItem, Category

class MenuItemTest(TestCase):
    def test_get_item(self):
        category = Category.objects.create(title="Dessert", slug="dessert")
        item = MenuItem.objects.create(title="Ice Cream", price=5.00, category=category)
        self.assertEqual(str(item), "Ice Cream")