from django.db import models

class Sale(models.Model):
    product_name = models.ForeignKey('Product', on_delete=models.CASCADE, verbose_name="Nome do produto")
    buyer_name = models.CharField(max_length=255, verbose_name="Nome do comprador")
    quantity = models.IntegerField(verbose_name="Quantidade vendida")
    sale_date = models.DateTimeField(auto_now_add=True, verbose_name="Data da venda")

    def __str__(self):
        return f"{self.buyer_name} - {self.product_name} - {self.quantity} units sold on {self.sale_date}"
    
    class Meta:
        verbose_name = "Venda"
        verbose_name_plural = "Vendas"
        ordering = ['-sale_date']

    def last_sale(self):
        return Sale.objects.order_by('-sale_date').first()



class Product(models.Model):
    name = models.CharField(max_length=255, verbose_name="Nome do produto")
    description = models.TextField(verbose_name="Descrição do produto")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Preço do produto")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Produto"
        verbose_name_plural = "Produtos"