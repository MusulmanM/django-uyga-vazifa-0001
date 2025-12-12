from django.db import models


# Create your models here.
class Kompyuter(models.Model):
    name = models.CharField(max_length=100)
    brend = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=10, decimal_places=1, default=0)
    image = models.ImageField(upload_to='kompyuter/', blank=True, null=True)
    desc = models.TextField(max_length=350)
    stock = models.BooleanField(default=True)
    xotira = models.CharField(max_length=50)
    ram = models.CharField(max_length=30)
    ekran_olchami = models.CharField(max_length=30)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
