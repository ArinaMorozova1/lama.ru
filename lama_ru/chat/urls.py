from django.urls import path

from .views import ChatWindow

urlpatterns = [
    path('', ChatWindow, name='chat'),
]