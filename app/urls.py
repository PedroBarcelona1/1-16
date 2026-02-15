from django.urls import path
from . import views

app_name = 'app'

urlpatterns = [
    path('', views.app_home, name='home'), 
    path('products/', views.products_list, name='products_list'),
]
