from django.shortcuts import render
from django.http import JsonResponse
from .models import Sale
import json
from django.views.decorators.csrf import csrf_exempt
from datetime import datetime, timedelta
from django.db.models import Sum
import csv
from django.http import HttpResponse
from django.utils import timezone
import requests


ANALYTICS_API_URL = 'http://127.0.0.1:8000/analytics/api/record/'


def pos_home(request):
    if request.method == 'POST':
        item = request.POST.get('item')
        quantity = int(request.POST.get('quantity'))
        price = float(request.POST.get('price'))
        total = quantity * price
        timestamp = timezone.now()

        Sale.objects.create(item=item, quantity=quantity, price=price, total=total, timestamp=timestamp)

        # 🔥 Push to analytics
        sale_data = {
            "item": item,
            "quantity": quantity,
            "price": price,
            "total": total,
            "timestamp": timestamp.isoformat()
        }
        send_to_analytics(sale_data)

        messages.success(request, 'Sale recorded successfully.')
        return redirect('pos_home')

    return render(request, 'pos/pos.html')


@csrf_exempt
def process_checkout(request):
    if request.method == "POST":
        data = json.loads(request.body)
        for item in data.get("cart", []):
            Sale.objects.create(
                item=item["item"],
                quantity=item["quantity"],
                price=item["price"],
                total=item["total"]
            )

            # 🔥 Push to analytics
            sale_data = {
                "item": item["item"],
                "quantity": item["quantity"],
                "price": item["price"],
                "total": item["total"]
            }
            send_to_analytics(sale_data)

        return JsonResponse({"message": "Sales recorded successfully."})
    return JsonResponse({"error": "Invalid request"}, status=400)


def sales_report(request):
    filter_option = request.GET.get('filter', 'all')
    sales = Sale.objects.all()

    if filter_option == 'daily':
        sales = sales.filter(timestamp__date=datetime.today().date())
    elif filter_option == 'weekly':
        week_ago = datetime.today() - timedelta(days=7)
        sales = sales.filter(timestamp__gte=week_ago)
    elif filter_option == 'monthly':
        month_ago = datetime.today() - timedelta(days=30)
        sales = sales.filter(timestamp__gte=month_ago)

    total_revenue = sales.aggregate(Sum('total'))['total__sum'] or 0
    return render(request, 'pos/sales_report.html', {
        'sales': sales,
        'total': total_revenue,
        'filter_option': filter_option,
    })
    
    
def export_sales_csv(request):
    sales = Sale.objects.all()
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="sales_report.csv"'

    writer = csv.writer(response)
    writer.writerow(['Item', 'Quantity', 'Price', 'Total', 'Timestamp'])

    for sale in sales:
        writer.writerow([sale.item, sale.quantity, sale.price, sale.total, sale.timestamp])

    return response


def send_to_analytics(sale_data):
    try:
        requests.post(ANALYTICS_API_URL, json=sale_data)
    except Exception as e:
        print(f"[Analytics Sync Error]: {e}")
