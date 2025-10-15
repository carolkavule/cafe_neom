from django.urls import path
from . import views


urlpatterns = [
    path('', views.home, name='home'),
    path('menu/<int:item_id>/', views.menu_detail, name='menu_detail'),
    path('bookings/', views.booking_list, name='booking_list'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('cart/', views.view_cart, name='view_cart'),
    path('cart/panel/', views.cart_panel, name='cart_panel'),
    path('add-to-cart/<int:item_id>/', views.add_to_cart, name='add_to_cart'),
    path('reviews/', views.review_list, name='review_list'),
    path('reviews/<int:review_id>/approve/', views.approve_review, name='approve_review'),
    path('reviews/<int:review_id>/reject/', views.reject_review, name='reject_review'),
]

