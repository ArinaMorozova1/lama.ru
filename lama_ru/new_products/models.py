from django.db import models

class NewProduct(models.Model):
    name = models.CharField(max_length=50, unique=True)
    description = models.TextField()
    price = models.DecimalField(max_digits=6, decimal_places=2)
    quantity = models.PositiveBigIntegerField(default=0)
    image_main = models.ImageField(upload_to='products_images', default='')
    image_addition = models.ImageField(upload_to='products_images', default='')
