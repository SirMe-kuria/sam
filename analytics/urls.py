from django.urls import path
from . import views

urlpatterns = [
    path('', views.analytics_view, name='analytics'),
    path('api/kpis/', views.get_kpis, name='get_kpis'),
    path('api/trend/<str:item_name>/', views.item_sales_trend, name='item_sales_trend'),
    path('api/monthly/', views.monthly_comparison, name='monthly_comparison'),
    path('export/csv/', views.export_csv, name='export_csv'),
]
