from django.shortcuts import render
from .models import Sale, Product

def homepage(request):
    produtos = Product.objects.all()
    return render(request, 'homepage.html', {'produtos': produtos})


def last_sale(request):
    last_sale = Sale.objects.order_by('-sale_date').first()
    return render(request, 'partials/sale.html', {'last_sale': last_sale})
