from django.db import models

from users.models import User


class Product(models.Model):
    name = models.CharField(max_length=50, unique=True)
    description = models.TextField()
    price = models.DecimalField(max_digits=3, decimal_places=0)
    quantity = models.PositiveIntegerField(default=0)
    image_main = models.ImageField(upload_to='products_images', default='')
    image_addition = models.ImageField(upload_to='products_images', default='')


    class Meta:
        verbose_name = 'Product'
        verbose_name_plural = 'Products'

    def __str__(self):
        return self.name