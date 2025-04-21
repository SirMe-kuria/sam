from django import forms
from .models import QualityReport

class QualityReportForm(forms.ModelForm):
    class Meta:
        model = QualityReport
        fields = ['item_name', 'inspector', 'quality_status', 'notes']
