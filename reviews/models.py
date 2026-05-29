from django.contrib.auth.models import User
from django.db import models
from menu.models import Dish
from django.core.validators import MinValueValidator, MaxValueValidator


class Review(models.Model):
    dish = models.ForeignKey('menu.Dish',on_delete=models.CASCADE,related_name='reviews')
    user = models.ForeignKey('auth.User',on_delete=models.CASCADE)
    rating = models.PositiveSmallIntegerField(validators=[MinValueValidator(1),MaxValueValidator(5)])
    comment = models.TextField()
    approved = models.BooleanField(default=False)