from django.urls import path

from .api.api import product_api_view
from  .views import home
urlpatterns = [
    path('', home, name='home'),
    path('product/', product_api_view, name='product_api_iew'),
    path('product/<int:pk>/', product_api_view, name='product_api_iew'),


]