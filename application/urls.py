from django.urls import path
from . import views
urlpatterns = [
    path('', views.home, name='homePage'),
    path('about/', views.about, name='aboutPage'),
    path('contact/', views.contact, name='contactPage'),
    path('product/<slug:slug>/', views.detailProduct, name='detailProductPage'),
    path('product/', views.product, name='productPage'),
    path('category/<slug>/', views.category, name='categoryPage')
]

