from django.shortcuts import render
from .models import Product

def product_list(request):
    # Retrieve all Product objects from the database
    products = Product.objects.all()
    
    # Pass them to the template
    return render(request, 'product_list.html', {'products': products})