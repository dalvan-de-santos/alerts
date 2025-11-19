from django.contrib import admin
from .models import Sale, Product

@admin.register(Sale)
class SaleAdmin(admin.ModelAdmin):
    list_display = ('product_name', 'buyer_name', 'quantity', 'sale_date')
    search_fields = ('product_name__name', 'buyer_name')
    list_filter = ('sale_date',)
    ordering = ('-sale_date',)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price')
    search_fields = ('name',)
    ordering = ('name',)
