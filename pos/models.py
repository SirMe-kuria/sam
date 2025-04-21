from django.db import models

class Sale(models.Model):
    item = models.CharField(max_length=100)
    quantity = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    total = models.DecimalField(max_digits=10, decimal_places=2)
    timestamp = models.DateTimeField(auto_now_add=True)
    
 

    def __str__(self):
        return f"{self.item} - {self.quantity} pcs"
