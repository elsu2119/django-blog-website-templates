from django.shortcuts import render,HttpResponse 

# Create your views here.
def home(indx) :
    return HttpResponse('this is home page')

def blog(indx) :
    return HttpResponse('this is blog page')