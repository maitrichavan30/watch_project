from django.urls import path
from . import views

urlpatterns = [
    path('', views.base_page, name='base_page'),
    path('home/', views.home_page, name='home_page'),
    path('men/', views.men_page, name='men_page'),
    path('women/', views.women_page, name='women_page'),
    path('about/', views.about_page, name='about_page'),
    path('contact/', views.contact_page, name='contact_page'),
    path('cart/', views.cart_page, name='cart_page'),
]