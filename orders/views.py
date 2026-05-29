from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.mixins import LoginRequiredMixin

from cart.models import Cart, CartItem

from django.views.generic import ListView, DetailView, View

from .models import Order, OrderItem

from django.views.generic import FormView
from django.urls import reverse_lazy

from .forms import CheckoutForm


class CheckoutView(LoginRequiredMixin, FormView):
    template_name = 'orders/checkout.html'
    form_class = CheckoutForm
    success_url = reverse_lazy('order_success')

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()

        profile = self.request.user.profile

        kwargs['initial'] = {
            'phone': profile.phone,
            'address': profile.address,
        }

        return kwargs

    def form_valid(self, form):

        order = form.save(commit=False)

        order.user = self.request.user

        order.save()

        return super().form_valid(form)

class OrderSuccessView(LoginRequiredMixin, View):
    def get(self, request):
        return render(request, 'orders/order_success.html')

class OrderListView(LoginRequiredMixin, ListView):
    model = Order

    template_name = 'orders/order_list.html'

    context_object_name = 'orders'

    def get_queryset(self):
        return Order.objects.filter(
            user=self.request.user
        ).order_by('-created_at')

class OrderDetailView(LoginRequiredMixin, DetailView):
    model = Order

    template_name = 'orders/order_detail.html'

    context_object_name = 'order'

    def get_queryset(self):
        return Order.objects.filter(
            user=self.request.user
        )


class ReorderView(LoginRequiredMixin, View):

    def post(self, request, pk):
        order = get_object_or_404(Order,id=pk,user=request.user)

        cart, created = Cart.objects.get_or_create(user=request.user)

        for item in order.items.all():

            cart_item, created = CartItem.objects.get_or_create(cart=cart,dish=item.dish)

            if not created:
                cart_item.quantity += item.quantity
            else:
                cart_item.quantity = item.quantity

            cart_item.save()

        return redirect('cart')

