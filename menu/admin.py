from django.contrib import admin
from .models import Category, Dish


admin.site.register(Category)


@admin.register(Dish)
class DishAdmin(admin.ModelAdmin):
    list_display = [
        'name',
        'price',
        'available',
        'is_promo'
    ]

    list_filter = [
        'available',
        'category'
    ]

    search_fields = ['name']