from django.db import models

class Tag(models.Model):
    name = models.CharField(max_length=50)

class Product(models.Model):
    name = models.CharField(max_length=20)
    price = models.DecimalField(decimal_places=2, max_digits=6)
    stock = models.IntegerField()
    description = models.TextField()
    image = models.ImageField(upload_to='product_images/', blank=True, null=True)