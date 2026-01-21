from django.db import models

# Create your models here.
from django.db import models

class Order(models.Model):
    product_id = models.IntegerField("ID товара")
    product_name = models.CharField("Название товара", max_length=255)
    quantity = models.PositiveIntegerField("Количество", default=1)
    total_price = models.DecimalField("Итоговая стоимость", max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Заказ #{self.id} - {self.product_name}"