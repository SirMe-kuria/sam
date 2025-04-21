from django.db import models

class QualityReport(models.Model):
    item_name = models.CharField(max_length=100)
    inspection_date = models.DateField(auto_now_add=True)
    inspector = models.CharField(max_length=100)
    
    QUALITY_CHOICES = [
        ('Excellent', 'Excellent'),
        ('Good', 'Good'),
        ('Fair', 'Fair'),
        ('Poor', 'Poor'),
        ('Rejected', 'Rejected'),
    ]
    
    quality_status = models.CharField(max_length=20, choices=QUALITY_CHOICES)
    notes = models.TextField(blank=True)

    def __str__(self):
        return f"{self.item_name} - {self.quality_status}"
