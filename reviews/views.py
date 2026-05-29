from django.shortcuts import render
from django.views.generic import CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy

from .models import Review
# Create your views here.

class AddReviewView(LoginRequiredMixin, CreateView):
    model = Review

    fields = ['rating', 'comment']

    template_name = 'reviews/add_review.html'

    def form_valid(self, form):
        form.instance.user = self.request.user

        form.instance.dish_id = self.kwargs['dish_id']

        form.instance.approved = False

        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy(
            'dish_detail',
            kwargs={'pk': self.kwargs['dish_id']}
        )

