from django.views.generic import TemplateView, ListView
 
from .models import Search
 
 
class HomePageView(TemplateView):
    template_name = 'home.html'


class SearchResultsView(ListView):
    model = Search
    template_name = 'search_results.html'