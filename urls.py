
from django.urls import path
from shop.views import home , about, greeting, my_function, my_function2

urlpatterns = [
    path('home/',home,), # home degan url ga home degan view biriktirayapmiz
    path('about/', about,),
    path('hello/<str:name>', greeting),
    path('teenager_or_not/<int:age>', my_function),
    path('uzbekiston_viloyatlari/<str:region>', my_function2)
]
