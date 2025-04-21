from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse, HttpResponse
from django.utils import timezone
from django.utils.timezone import now
from datetime import timedelta
from django.db.models import Sum
import csv
import json

from pos.models import Sale  # POS app model

def analytics_view(request):
    return render(request, 'analytics.html')


def get_kpis(request):
    today = now().date()
    week_start = today - timedelta(days=today.weekday())
    month_start = today.replace(day=1)

    total_today = Sale.objects.filter(timestamp__date=today).aggregate(Sum('total'))['total__sum'] or 0
    total_week = Sale.objects.filter(timestamp__date__gte=week_start).aggregate(Sum('total'))['total__sum'] or 0
    total_month = Sale.objects.filter(timestamp__date__gte=month_start).aggregate(Sum('total'))['total__sum'] or 0

    today_qty = Sale.objects.filter(timestamp__date=today).aggregate(Sum('quantity'))['quantity__sum'] or 0

    return JsonResponse({
        'today_sales': float(total_today),
        'today_quantity': today_qty,
        'week_sales': float(total_week),
        'month_sales': float(total_month),
    })


def item_sales_trend(request, item_name):
    today = timezone.now().date()
    past_7 = today - timedelta(days=6)

    data = Sale.objects.filter(item=item_name, timestamp__date__gte=past_7)
    trend = {}
    for i in range(7):
        day = past_7 + timedelta(days=i)
        total = data.filter(timestamp__date=day).aggregate(Sum('total'))['total__sum'] or 0
        trend[day.strftime('%a')] = float(total)

    return JsonResponse(trend)


def monthly_comparison(request):
    now_ = timezone.now()
    last_month_date = now_ - timedelta(days=30)

    this_month = Sale.objects.filter(timestamp__month=now_.month, timestamp__year=now_.year)
    last_month = Sale.objects.filter(timestamp__month=last_month_date.month, timestamp__year=last_month_date.year)

    this_total = this_month.aggregate(Sum('total'))['total__sum'] or 0
    last_total = last_month.aggregate(Sum('total'))['total__sum'] or 0

    return JsonResponse({
        'this_month': float(this_total),
        'last_month': float(last_total),
    })


def export_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="sales_analytics.csv"'

    writer = csv.writer(response)
    writer.writerow(['Item', 'Quantity', 'Price', 'Total', 'Timestamp'])

    for sale in Sale.objects.all():
        writer.writerow([sale.item, sale.quantity, sale.price, sale.total, sale.timestamp])

    return response
