
from django.urls import path
from . import views


urlpatterns = [
    path('', views.products, name='products'),
    path('<int:pk>/', views.product_detail, name='product_detail'),
    path('create-shop/', views.create_shop, name='create_shop'),
    path('add-product/', views.add_product, name='add_product'),
    path('shops/', views.shop_list, name='shop_list'),
    path('shops/<int:pk>/', views.shop_detail, name='shop_detail'),
]
