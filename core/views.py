from django.shortcuts import render

def home_view(request):
    return render(request, 'home.html')

def products_view(request):
    return render(request, 'products.html')

def product_detail_view(request, id):
    return render(request, 'product_detail.html', {'product_id': id})
