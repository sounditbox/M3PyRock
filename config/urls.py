from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('products/', include('products.urls', namespace='products')),
    # path('users/', include('users.urls', namespace='users')),
    # path('orders/', include('orders.urls', namespace='orders')),
    # path('api/', include('api.urls', namespace='api')),
    # path('reviews/', include('reviews.urls', namespace='reviews')),
]
