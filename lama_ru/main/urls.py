from django.urls import path
from . import views

urlpatterns = [
    path('', views.index),
    path('catalog', views.catalog),
    path('basket', views.basket),
    path('wishlist', views.wishlist),
    path('loginout', views.loginout)
]
