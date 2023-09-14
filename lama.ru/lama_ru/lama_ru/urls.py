from django.contrib import admin
from django.urls import path, include, re_path

from django.conf import settings
from django.views.static import serve
from django.conf.urls.static import static

static_urlpatterns = [
    re_path(r"^static/(?P<path>.*)$", serve, {"document_root": settings.STATIC_ROOT}),
]

urlpatterns = [
    path('admin/', admin.site.urls, name='admin'),
    path('', include('main.urls')),
    path('users/', include('users.urls')),
    path('products_data/', include('products_data.urls')),
    path("", include(static_urlpatterns)),
]

if settings.DEBUG:
    urlpatterns.append(path("__debug__/", include("debug_toolbar.urls")))
