from django.urls import path
from . import views

app_name = 'shop'

urlpatterns = [
    path('', views.home, name='home'),
    path('product', views.products, name='products'),
    path('product/<slug:slug>/', views.product_detail, name='product_detail'),
    path('cart/', views.cart, name='cart'),
    path('cart/remove/<int:id>/', views.remove_from_cart, name='remove_cart'),
    path('cart/update/<int:id>/', views.update_quantity, name='update_quantity'),
    path('cart/save/<int:id>/', views.move_to_saved, name='save_for_later'),
    path('cart/move-to-cart/<int:id>/', views.move_to_cart, name='move_to_cart'),
]
