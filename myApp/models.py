from django.db import models

from django.db import models
from decimal import Decimal 

class Product(models.Model):
    CATEGORY_CHOICES = [
        ('PC', 'PC'),
        ('Laptop', 'Laptop'),
        ('RAM', 'RAM'),
        ('SSD', 'SSD'),
        ('Monitor', 'Monitor'),
        ('Cabinet', 'Cabinet'),
    ]
    
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=10, choices=CATEGORY_CHOICES)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock_quantity = models.PositiveIntegerField()
    image = models.ImageField(upload_to='product_images/')
    
    def __str__(self):
        return self.name
from django.db import models
from django.contrib.auth.models import User
from myApp.models import Product  # Replace with the actual location of your Product model

from decimal import Decimal

class Cart(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='cart')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Cart of {self.user.username}"

    def total_price(self):
        total = Decimal('0.00')  # Start with a Decimal value
        for item in self.items.all():  # Assuming Cart has a relationship to CartItem
            total += item.product.price * item.quantity  # Ensure this is multiplied by a Decimal
        return total


class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.product.name} - {self.quantity} pcs"

    def get_total_price(self):
        return self.product.price * self.quantity


from django.db import models
from django.contrib.auth.models import User

class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    payment_method = models.CharField(max_length=100)
    status = models.CharField(max_length=50, default='Pending')  # Status can be 'Pending', 'Completed', etc.
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order #{self.id}"


class Wishlist(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='wishlist')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='wishlist_items')
    added_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.product.name}"
