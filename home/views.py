from django.shortcuts import render, HttpResponse
from .models import contact
from django.contrib import messages

def home(request):
    return render(request, 'home/home.html')
def contact(request):
    messages.error (request,  'welcome to contact  us page')

    if request.method=="POST":
        name=request.POST.get('name','')
        email=request.POST.get('email','')
        phone=request.POST.get('phone','')
        content=request.POST.get('content','')
        
        print(name,email,phone,content)
   
        
    return render(request, 'home/contact.html')

def about(request):
    return render(request, 'home/about.html')



# Create your views here.
