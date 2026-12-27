from django.urls import path
from . import views

urlpatterns = [
    path('add-cart/<int:pk>/', views.addtocart, name='addcart'),
    path('view-cart/', views.viewcart, name='viewcart'),
    path('checkout/', views.checkout, name='checkout'),
    path('confirm-order/', views.confirmorder, name='confirmorder'),
    path('cart/',views.AddCartAPIView.as_view()),
    path('cart/<int:pk>/',views.ModifyCartAPIView.as_view())
]
