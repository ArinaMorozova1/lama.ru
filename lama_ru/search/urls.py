from django.urls import path
 
from .views import HomePageView, SearchResultsView
 
urlpatterns = [
    path('', HomePageView.as_view(), name='search'),
    path('results/', SearchResultsView.as_view(), name='search_results'),
]