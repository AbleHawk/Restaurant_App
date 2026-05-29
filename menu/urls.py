from django.urls import path
from .views import DishListView, DishDetailView

urlpatterns = [
    path('', DishListView.as_view(), name='menu'),

    path(
        'dish/<int:pk>/',
        DishDetailView.as_view(),
        name='dish_detail'
    ),
]
