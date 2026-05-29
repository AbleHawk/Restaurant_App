from django.shortcuts import render
from django.views.generic import ListView, DetailView

from .models import Dish
# Create your views here.
class DishListView(ListView):
    model = Dish
    template_name = 'menu/dish_list.html'
    context_object_name = 'dishes'

    paginate_by = 6

    def get_queryset(self):
        queryset = Dish.objects.filter(available=True)

        search = self.request.GET.get('search')

        if search:
            queryset = queryset.filter(name__icontains=search)

        return queryset

class DishDetailView(DetailView):
    model = Dish
    template_name = 'menu/dish_detail.html'
    context_object_name = 'dish'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['reviews'] = self.object.reviews.filter(
            approved=True
        )

        return context