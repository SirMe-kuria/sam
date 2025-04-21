from django.shortcuts import render
from pos.models import Sale
from django.utils import timezone 


def home(request):
    today = timezone.now().date()
    sales_today = Sale.objects.filter(timestamp__date=today)
    total_sales = sum(sale.total for sale in sales_today)

    context = {
        'total_sales_today': total_sales
    }
    return render(request, 'home.html', context)
