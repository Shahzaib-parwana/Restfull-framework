from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def api_testing(request):
    return HttpResponse('How was it working..')