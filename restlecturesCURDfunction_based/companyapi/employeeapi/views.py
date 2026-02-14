from django.shortcuts import render
from rest_framework.response import Response
import io,json
from rest_framework.parsers import JSONParser
from .models import *
from .serilizers import *
from rest_framework.renderers import JSONRenderer
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
# Create your views here.
@csrf_exempt
def company(request):
   if request.method=='GET':
        json_data = request.body
        stream = io.BytesIO(json_data)
        pythondata = JSONParser().parse(stream)
        id = pythondata.get('id')
        if id is not None:
            company = Companyes.objects.get(id=id)
            serializer = CompanyesSerializer(company)
            company_json_data = JSONRenderer().render(serializer.data)
            return HttpResponse(company_json_data, content_type='application/json')
        else:
            company = Companyes.objects.all()
            serializer = CompanyesSerializer(company, many=True)
            company_json_data = JSONRenderer().render(serializer.data)
            return HttpResponse(company_json_data, content_type='application/json')
   elif request.method == 'POST':
        json_data = request.body
        stream = io.BytesIO(json_data)
        pythondata = JSONParser().parse(stream)
        serializer = CompanyesSerializer(data = pythondata)
        if serializer.is_valid():
            serializer.save()
            res = {'msg':'Data Created'}
            json_res  = JSONRenderer().render(res)
            return HttpResponse(json_res, content_type='application/json')
        else:
            
            json_res  = JSONRenderer().render(serializer.errors)
            return HttpResponse(json_res, content_type='application/json') 
   elif request.method == 'PUT':
       json_data = request.body
       stream = io.BytesIO(json_data)
       pythondata = JSONParser().parse(stream)
       id = pythondata.get('id')
       company = Companyes.objects.get(id =id)
       serializer = CompanyesSerializer(company,  data = pythondata,partial =True)
       if serializer.is_valid():
           serializer.save()
           res = {'msg':'Data updated..'}
           json_res = JSONRenderer().render(res)
           return HttpResponse(json_res, content_type = 'application/json')
       else:    
           json_res = JSONRenderer().render(serializer.errors)
           return HttpResponse(json_res ,content_type= 'application/json')
       
            