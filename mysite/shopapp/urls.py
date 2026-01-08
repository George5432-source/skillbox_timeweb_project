from django.urls import path
from .views import (
    GroupsListView,
    ProductsListView,
    ProductDetailsView,
    OrdersListView,
    OrderDetailView,
    ProductCreateView,
    ProductUpdateView,
    ProductDeleteView,
    OrderCreateView,
    OrderDeleteView,
    OrderUpdateView
)

app_name = "shopapp"

urlpatterns = [
    path("groups/", GroupsListView.as_view(), name="groups_list"),
    path("products/", ProductsListView.as_view(), name="products_list"),
    path("products/create/", ProductCreateView.as_view(), name="product_create"),
    path("products/<int:pk>/", ProductDetailsView.as_view(), name="product_details"),
    path("products/<int:pk>/update/", ProductUpdateView.as_view(), name="product_update"),
    path("products/create/", ProductCreateView.as_view(), name="product_create"),
    path("products/<int:pk>/confirm-delete/", ProductDeleteView.as_view(), name="product_delete"),
    path("orders/", OrdersListView.as_view(), name="order_list"),
    path("orders/create/", OrderCreateView.as_view(), name="order_create"),
    path("orders/<int:pk>/", OrderDetailView.as_view(), name="order_detail"),
    path("orders/<int:pk>/confirm-delete", OrderDeleteView.as_view(), name="order_delete"),
    path("orders/<int:pk>/update/", OrderUpdateView.as_view(), name="order_update"),
]
