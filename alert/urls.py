from django.urls import path
from .views import homepage, last_sale

urlpatterns = [
    path('', homepage, name='homepage'),
    path("last-sale/", last_sale, name="last_sale"),
]
