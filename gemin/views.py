from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def gemin(request):
    return HttpResponse('salom sizga qanday yordam bera olaman?')