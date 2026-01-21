from django.db import models

# Create your models here.
from django.db import models

class Product(models.Model):
    name = models.CharField("Название", max_length=255)
    description = models.TextField("Описание", blank=True)
    price = models.DecimalField("Цена", max_digits=10, decimal_places=2)
    is_active = models.BooleanField("Активен", default=True)

    def __str__(self):
        return self.name