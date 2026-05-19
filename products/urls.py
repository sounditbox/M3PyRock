from django.urls import path

from products.views import GuidesView, ProductListView, ProductDetailView

app_name = 'products'

urlpatterns = [
    path('', ProductListView.as_view(), name='product-list'),

    path('<slug:slug>/', ProductDetailView.as_view(),
         name='product-detail'),

    path('guides/', GuidesView.as_view(), name='guides'),

]
