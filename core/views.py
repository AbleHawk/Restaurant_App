from django.views.generic import TemplateView

from menu.models import Dish

class HomeView(TemplateView):
    template_name = 'core/home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['promo_dishes'] = Dish.objects.filter(
            is_promo=True,
            available=True
        )[:4]

        context['new_dishes'] = Dish.objects.filter(
            available=True
        ).order_by('-created_at')[:4]

        return context