from django.db import models
from django.utils.text import slugify


class Product(models.Model):
    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField()
    image = models.ImageField(upload_to='products/')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    slug = models.SlugField(max_length=100 ,blank=True)

    def save(self,*args , **kwargs):
        if not self.slug:
            self.slug = slugify(f'{self.name}')
        super().save(*args , **kwargs)

    def __str__(self):
        return f'{self.name}'
