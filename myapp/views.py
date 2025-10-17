from django.shortcuts import render
from .models import Product
# Create your views here.
def home(request):
    return render(request,'home.html')
def type_details(request):
    types=Product.objects.values_list('type',flat=True).distinct()
    return render(request,'type.html',{'types':types})
def product_details(request,t):
    product=Product.objects.filter(type=t)
    return render(request,'product_details.html',{'product':product,'t':t})
