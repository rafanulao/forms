from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from .models import Login

# Create your views here.
def index(request):
    context = {}
    template = loader.get_template("index.html");
    return HttpResponse(template.render(context, request));

def login(request):
    email = request.POST["email"]
    password = request.POST["password"]
    context = {"usersemail": email}
    template = loader.get_template("index.html");
    return HttpResponse(template.render(context, request));

def details(request):
    detailsList = Login.objects.all
    context = {"details": detailsList}
    template = loader.get_template("details.html");
    return HttpResponse(template.render(context, request));
