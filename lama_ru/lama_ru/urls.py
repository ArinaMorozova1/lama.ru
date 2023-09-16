from django.contrib import admin
from django.urls import path, include, re_path

from django.conf import settings
from django.views.static import serve
from django.conf.urls.static import static
from django.conf.urls import url, include
from orders.views import stripe_webhook_view

static_urlpatterns = [
    re_path(r"^static/(?P<path>.*)$", serve, {"document_root": settings.STATIC_ROOT}),
]

urlpatterns = [
    path('admin/', admin.site.urls, name='admin'),
    path('', include('main.urls')),
    path('products/', include('products.urls')),
    path('users/', include('users.urls')),
    path('orders/', include('orders.urls')),
    path("", include(static_urlpatterns)),
    path("", include('search.urls')),
    url(r'^search/', include('search.urls')),
    path("webhook/stripe/", stripe_webhook_view, name= 'stripe_webhook'),
]

if settings.DEBUG:
    urlpatterns.append(path("__debug__/", include("debug_toolbar.urls")))
