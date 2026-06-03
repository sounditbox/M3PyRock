from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include

from config import settings
from products.views import ProductListView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('products/', include('products.urls', namespace='products')),
    path('users/', include('users.urls', namespace='users')),
    path('orders/', include('orders.urls', namespace='orders')),
    path('api/', include('api.urls', namespace='api')),
    path('reviews/', include('reviews.urls', namespace='reviews')),
    path('', ProductListView.as_view())
]
if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT,
    )
