from django.db import models


class Banner(models.Model):
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to='banners/')
    active = models.BooleanField(default=True)
    is_promo = models.BooleanField(default=False)

    def __str__(self):
        return self.title
