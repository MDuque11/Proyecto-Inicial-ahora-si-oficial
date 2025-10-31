from django.urls import path
from myapp import views

urlpatterns = [
    path('r/', views.api_request, name='hola'),
    path('h/', views.pagina, name="a"),
    path('g/', views.re, name="r")
]