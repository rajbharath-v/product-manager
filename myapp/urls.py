from django.urls import path
from . import views
urlpatterns=[
    path('',views.home,name='home'),
    path('type/',views.type_details,name='types'),
    path('product/<str:t>/',views.product_details,name='product'),


]