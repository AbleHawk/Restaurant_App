from django.urls import path

from .views import *

urlpatterns = [
    path('checkout/',CheckoutView.as_view(),name='checkout'),
    path('success/',OrderSuccessView.as_view(),name='order_success'),
    path('',OrderListView.as_view(),name='orders'),
    path('<int:pk>/',OrderDetailView.as_view(),name='order_detail'),
    path('reorder/<int:pk>/',ReorderView.as_view(),name='reorder'),
]