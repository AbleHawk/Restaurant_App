from django.urls import path
from .views import *


urlpatterns = [
    path('', CartView.as_view(), name='cart'),
    path('add/<int:dish_id>/', AddToCartView.as_view(), name='add_to_cart'),
    path('decrease/<int:item_id>/', DecreaseQuantityView.as_view(), name='decrease_quantity'),
    path('remove/<int:item_id>/', RemoveFromCartView.as_view(), name='remove_from_cart'),
]