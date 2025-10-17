from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
from admissions.models import Admission
def admission(request):
    return HttpResponse("<h1>welcome to admissions</h1>")

def products(request):
    # return HttpResponse("<h1>welcome to products</h1")
    return render(request,"products.html",{})

def services(request):
    # return HttpResponse("<h1>welcome to services</h1")
    return render(request,"services.html",{})

def login(request):
    return render(request,"login.html",{})

def home(request):
    # return render(request,"index.html",{})
    data=Admission.objects.all() 
    res=render(request, 'index.html',{'data':data})
    return res


