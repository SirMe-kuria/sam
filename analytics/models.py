# analytics/models.py
from django.db import models
from django.utils import timezone
from django.db.models import Sum
class SaleAnalytics(models.Model):
    item = models.CharField(max_length=100)
    quantity = models.IntegerField()
    price = models.FloatField()
    total = models.FloatField()
    timestamp = models.DateTimeField(auto_now_add=True)
