from django.shortcuts import render
from django.http import HttpResponse, JsonResponse

# Create your views here.


def home(request):
    return HttpResponse('Hello from home page')


def about(req):
    data = {
        'data': {
            'status_code': 200,
            'massage' : 'Hello from about page'
        }
    }
    return JsonResponse(data)

def greeting(request, name):
    return HttpResponse(f'<h1> Hello from {name}</h1>')

def my_function(request, age):
    if age > 18 :
        return HttpResponse('Bola teenager')
    
    return HttpResponse('Bola hali young')

def my_function2(request, region):

    viloyatlar = [
        "Andijon",
        "Buxoro",
        "Fargona",
        "Jizzax",
        "Namangan",
        "Navoiy",
        "Qashqadaryo",
        "Qoraqalpogiston Respublikasi",
        "Samarqand",
        "Sirdaryo",
        "Surxondaryo",
        "Toshkent",
        "Xorazm",
        "Toshkent",
    ]

    for r in viloyatlar:
        if r == region:
            return HttpResponse('Viloyat topildi')
        
    return HttpResponse('Viloyat topilmadi, siz otlab kettizov')
