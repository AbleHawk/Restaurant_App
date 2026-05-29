from django.views import View
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.mixins import LoginRequiredMixin

from menu.models import Dish
from .models import Cart, CartItem
class CartView(LoginRequiredMixin, View):
    def get(self, request):
        cart, created = Cart.objects.get_or_create(user=request.user)
        items = cart.items.all()

        total = sum(item.dish.price * item.quantity for item in items)

        return render(request, 'cart/cart.html', {
            'cart': cart,
            'items': items,
            'total': total
        })

class AddToCartView(LoginRequiredMixin, View):

    def post(self, request, dish_id):
        cart, created = Cart.objects.get_or_create(user=request.user)
        dish = get_object_or_404(Dish, id=dish_id)
        cart_item, created = CartItem.objects.get_or_create(cart=cart,dish=dish)
        if not created:
            cart_item.quantity += 1

        cart_item.save()

        return redirect('cart')

class DecreaseQuantityView(LoginRequiredMixin, View):
    def post(self, request, item_id):
        item = get_object_or_404(CartItem, id=item_id)

        if item.quantity > 1:
            item.quantity -= 1
            item.save()
        else:
            item.delete()

        return redirect('cart')

class RemoveFromCartView(LoginRequiredMixin, View):
    def post(self, request, item_id):
        item = get_object_or_404(CartItem, id=item_id)
        item.delete()

        return redirect('cart')