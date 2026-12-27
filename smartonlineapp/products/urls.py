from django.urls import path
from . import views
urlpatterns = [
    path('home/',views.home,name="homeurl"),
    path('detail/<int:pk>/',views.detailpage,name='detailurl'),
    path('addproduct',views.addproduct),
    path('product/',views.getproduct),
    path('product/<int:pk>/',views.modifyproduct),
]
