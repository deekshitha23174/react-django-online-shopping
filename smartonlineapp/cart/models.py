
from django.db import models
from django.contrib.auth.models import User
from products.models import Products


class Cart(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    cartid = models.AutoField(primary_key=True)
    created_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return str(self.cartid)


class CartItem(models.Model):
    cartitemid = models.AutoField(primary_key=True)
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE)
    product = models.ForeignKey(Products, on_delete=models.SET_NULL, null=True)
    quantity = models.IntegerField(default=1)
    amount=models.IntegerField(null=True)

    def __str__(self):
        return str(self.cartitemid)
