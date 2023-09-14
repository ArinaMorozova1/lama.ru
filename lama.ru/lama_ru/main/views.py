from django.shortcuts import render
from django.http import HttpResponse


def index(request):
    '''return HttpResponse("<h4>проверка работы</h4>")'''
    return render(request, 'main/main.html')


def catalog(request):
    return HttpResponse("<h4>каталог товаров</h4>")


def basket(request):
    return HttpResponse("<h4>корзина товаров</h4>")


def wishlist(request):
    return HttpResponse("<h4>избранное</h4>")


def loginout(request):
    return HttpResponse("<h4>вход и регистрация</h4>")
