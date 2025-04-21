from django.shortcuts import render, redirect
from .models import Item
from .forms import ItemForm

def inventory_list(request):
    items = Item.objects.all()
    return render(request, 'inventory_list.html', {'items': items})

def add_item(request):
    if request.method == "POST":
        form = ItemForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('inventory_list')
    else:
        form = ItemForm()
    return render(request, 'add_item.html', {'form': form})

def edit_item(request, item_id):
    item = Item.objects.get(id=item_id)
    if request.method == "POST":
        form = ItemForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('inventory_list')
    else:
        form = ItemForm(instance=item)
    return render(request, 'edit_item.html', {'form': form})
