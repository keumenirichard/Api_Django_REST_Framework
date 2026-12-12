from django.db import models
from django.urls import reverse

class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.FloatField()
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


    def get_absolute_url(self):
        return reverse('product_api_view_detail', kwargs={'pk': self.pk})
    
    def get_price_in_euros(self):
        return f"{self.price}£"

    def get_description(self):
        return f"{self.description} - {self.get_price_in_euros()}"

    def __str__(self):
        return self.name

