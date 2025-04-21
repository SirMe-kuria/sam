from django.db import models

class Item(models.Model):
    name = models.CharField(max_length=100)
    quantity = models.PositiveIntegerField()
    unit = models.CharField(max_length=20, default="kg")
    
    STATUS_CHOICES = [
        ('Good', 'Good'),
        ('Low Stock', 'Low Stock'),
        ('Out of Stock', 'Out of Stock'),
    ]
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Good')

    def __str__(self):
        return self.name
