from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('home/', views.home, name='home_page'),
    path('about/', views.about, name='about'),
    path('shop/', views.shop, name='shop'),
    path('product-origin/', views.product_origin,
         name='product_origin'),
    path('farmer-enterprises/', views.farmer_enterprises,
         name='farmer_enterprises'),
    path('contact/', views.contact, name='contact'),
    path('delivery/', views.delivery, name='delivery'),
]