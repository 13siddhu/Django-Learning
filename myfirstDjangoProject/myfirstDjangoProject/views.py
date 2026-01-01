#created my me
from django.http import HttpResponse
from django.shortcuts import render

def index(request):
    return HttpResponse("<button href='/nextpage' >next page </button")

def nextpage(request) :
    return HttpResponse("you came to the next bage")