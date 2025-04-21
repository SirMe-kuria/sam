from django.shortcuts import render, redirect
from .models import QualityReport
from .forms import QualityReportForm

def report_list(request):
    reports = QualityReport.objects.all()
    return render(request, 'report_list.html', {'reports': reports})

def add_report(request):
    if request.method == "POST":
        form = QualityReportForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('report_list')
    else:
        form = QualityReportForm()
    return render(request, 'add_report.html', {'form': form})

def edit_report(request, report_id):
    report = QualityReport.objects.get(id=report_id)
    if request.method == "POST":
        form = QualityReportForm(request.POST, instance=report)
        if form.is_valid():
            form.save()
            return redirect('report_list')
    else:
        form = QualityReportForm(instance=report)
    return render(request, 'edit_report.html', {'form': form})
