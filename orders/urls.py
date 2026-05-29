from django.urls import path, include

from orders.views import get_cart_view, add_to_cart, remove_from_cart_view, \
    clear_cart_view, CheckoutView

app_name = 'orders'
urlpatterns = [
    path('cart/', get_cart_view, name='cart'),
    path('cart/add/', add_to_cart, name='add_to_cart'),
    path('cart/remove/', remove_from_cart_view,
         name='remove_from_cart'),
    path('cart/clear/', clear_cart_view, name='clear_cart'),

    path('checkout/', CheckoutView.as_view(), name='checkout')
]
