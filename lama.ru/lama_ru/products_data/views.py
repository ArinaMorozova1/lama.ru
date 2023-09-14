from django.shortcuts import render

def products(request):
    return render(request, 'products_data/products_data.html')