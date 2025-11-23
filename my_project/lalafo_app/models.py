from django.db import models

from django.db import models
from phonenumber_field.modelfields import PhoneNumberField



class Category(models.Model):
    category_name = models.CharField(max_length=32, unique=True)
    category_image = models.ImageField (upload_to='category_image/')

    def __str__(self):
        return self.category_name


class Product(models.Model):
    product_name = models.CharField(max_length=64)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    phone_number = PhoneNumberField()
    user = models.CharField(max_length=32)
    product_type = models.BooleanField()
    description = models.TextField()
    product_image = models.ImageField(upload_to='product_image/')
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.product_image}-{self.category}'