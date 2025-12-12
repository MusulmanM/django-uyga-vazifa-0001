from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Telefon(models.Model):
    name = models.CharField(max_length=100)
    brendi=models.CharField(max_length=50)
    stock = models.IntegerField(default=0)
    xotira=models.CharField(max_length=15)
    price = models.DecimalField(max_digits=10,decimal_places=1,default=0)
    desc=models.TextField(blank=True,null=True)
    image = models.ImageField(upload_to="telefon/")
    created_at = models.DateField(auto_now_add=True)
    ram=models.CharField(max_length=15)
    updated_at = models.DateTimeField(auto_now=True)

    def str(self):
        return self.name


