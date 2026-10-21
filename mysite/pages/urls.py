# pages/urls.py
from django.urls import path
from . import views
from django.urls import path
from .views import calculate_square
from django.urls import path
from . import views

app_name = 'pages'

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contacts/', views.contacts, name='contacts'),
    path('products/', views.product_list, name='product_list'),
    path('products/<int:product_id>/', views.product_detail, name='product_detail'),
    path('greet/', views.greet, name = 'greet'),
    path('search/', views.search, name='search'),
    path('feedback/', views.feedback, name='feedback'),
    path('feedback/done/', views.feedback_done, name='feedback_done'),
    path('api/products/', views.api_products, name='api_products'),
    path('api/products/<int:product_id>/', views.api_product, name='api_product'),
    path('subscribe/', views.subscribe, name='subscribe'),
    path('info/', views.request_info, name='request_info'),
    path('square/<int:n>/', calculate_square, name='calculate_square'),
    path(
        "cities/",
        views.city_list,
        name="city_list"
    ),
    path(
        "cities/<int:city_id>/",
        views.city_detail,
        name="city_detail"
    ),
    path(
        "cities/count/",
        views.city_count,
        name="city_count"
    ),
]

