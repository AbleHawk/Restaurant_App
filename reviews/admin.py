from django.contrib import admin
from .models import Review


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = [
        'user',
        'dish',
        'rating',
        'approved'
    ]

    list_filter = ['approved']

    list_editable = ['approved']