from django.urls import path
from .views import ProductApiView, ProductDetailView, ProductDeleteView,ProductUpdateApiView,ProductCreateView,ProductMixedApiView

urlpatterns = [
    path('product/', ProductApiView.as_view(), name='products'),
    path('product/<int:id>/', ProductDetailView.as_view(), name='detail'),
    path('product/delete/<int:id>/', ProductDeleteView.as_view(), name='delete'),
    path('product/create/', ProductUpdateApiView.as_view(), name='create'),
    path('product/update/<int:id>/', ProductCreateView.as_view(), name='update'),
    path('product/mixed/<int:id>/', ProductMixedApiView.as_view(), name='mixed')
]