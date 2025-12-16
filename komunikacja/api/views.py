from django.http import JsonResponse
from django.shortcuts import render

def index(request):
    return render(request, "index.html")

def products(request):
    products_list = [
        {"id": 1, "name": "Laptop", "price": 3500},
        {"id": 2, "name": "Telefon", "price": 2500},
        {"id": 3, "name": "Monitor", "price": 1200},
    ]

    return JsonResponse(products_list, safe=False)
