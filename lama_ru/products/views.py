from django.contrib.auth.decorators import login_required
from django.shortcuts import HttpResponseRedirect
from django.views.generic.base import TemplateView
from django.views.generic.list import ListView
from django.core.paginator import Paginator

from common.views import TitleMixin

from .models import Bag, Product


class CatalogListView(TitleMixin, ListView):
    model = Product
    template_name = 'products/shop.html'
    title = 'магазин'

    def get_context_data(self, *, object_list=None, **kwargs):
        context = super(CatalogListView, self).get_context_data()
        context['products'] = Product.objects.all()
        return context


class ProductListView(ListView):
    model = Product
    template_name = 'products/product_page.html'

    def get_context_data(self, *, object_list=None, **kwargs):
        context = super(ProductListView, self).get_context_data()
        product_id = self.kwargs.get('product_id')
        context['title'] = Product.objects.filter(id=product_id).first().name.lower()
        context['product'] = Product.objects.get(id=product_id)
        return context


class WishlistView(TitleMixin, TemplateView):
    template_name = 'products/wishlist.html'
    title = 'избранное'


class BagView(TitleMixin, TemplateView):
    template_name = 'products/bag.html'
    title = 'корзина'


@login_required
def bag_add(request, product_id):
    product = Product.objects.get(id=product_id)
    bags = Bag.objects.filter(user=request.user, product=product)

    if not bags.exists():
        Bag.objects.create(user=request.user, product=product, quantity=1)
    else:
        bag = bags.first()
        bag.quantity += 1
        bag.save()

    return HttpResponseRedirect(request.META['HTTP_REFERER'])


@login_required
def bag_remove(request, bag_id):
    bag = Bag.objects.get(id=bag_id)
    bag.delete()
    return HttpResponseRedirect(request.META['HTTP_REFERER'])


@login_required
def bag_minus(request, bag_id):
    bag = Bag.objects.get(id=bag_id)
    if bag.quantity == 1:
        bag.delete()
    else:
        bag.quantity -= 1
        bag.save()

    return HttpResponseRedirect(request.META['HTTP_REFERER'])


@login_required
def bag_plus(request, bag_id):
    bag = Bag.objects.get(id=bag_id)
    product = Product.objects.get(id=bag.product_id)

    if product.quantity > bag.quantity:
        bag.quantity += 1
        bag.save()

    return HttpResponseRedirect(request.META['HTTP_REFERER'])



#def products(request, category_id=None, page=1):
    #context = {
        #'title': 'Store - Каталог',
        #'categories': ProductCategory.objets.all(),
        #'products': Product.objects.filter
