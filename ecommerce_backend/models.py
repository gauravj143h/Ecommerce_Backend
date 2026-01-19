from django.db import models

# Create your models here.
class Product(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.FloatField()
    image = models.ImageField(upload_to="ecommerce_backend/")
    quantity = models.IntegerField(default=1)
    
    def __str__(self):
     return self.name
