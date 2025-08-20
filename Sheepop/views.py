from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from .models import employer

# Create your views here.
def home(response):
    template = loader.get_template('products/listProduct.html')
    return HttpResponse(template.render())

def view_Employer(request):
    myEmployer = employer.objects.all().values()
    template = loader.get_template('employer/manageEmployer.html')
    context = {
        'myEmployer': myEmployer,
    }
    return HttpResponse(template.render(context, request))

def view_detailEmployer(request, id):
    detailEmployer = employer.objects.get(employer_id = id)
    template = loader.get_template('employer/detailEmployer.html')
    context = {
        'myEmployer': detailEmployer
    }
    return HttpResponse(template.render(context,request))

def main(response):
    template = loader.get_template('main.html')
    return HttpResponse(template.render())