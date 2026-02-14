from django.shortcuts import render
from .models import *
from .serializars import *
from rest_framework.generics import GenericAPIView
from rest_framework.generics import ListAPIView, CreateAPIView, RetrieveAPIView, UpdateAPIView, DestroyAPIView
#is ki madad sa hum serf 2 line likh kar CRUD operation perform kar sakty hain
#i.e
# class EmployeeList(ListAPIView, CreateAPIView):
#     queryset = Employee.objects.all()
#     serializer_class = EmployeeSerializer

#or update and delete
# class Employee_update_delete_retrive(RetrieveUpdateAPIView, UpdateAPIView, DestroyAPIView):
#     queryset = Employee.objects.all()
#     serializer_class = EmployeeSerializer
# is ma or b methods hota hain jese list, create, retrieve, update, destroyhum ak sath kr sakta hain
# i.e (RetriveUpdateDestroyAPIView) is ma hum ak sath 3 methods ko use kr sakta hain
# i.e (RetriveUpdateAPIView, UpdateAPIView, DestroyAPIView)

from rest_framework.mixins import ListModelMixin, CreateModelMixin, RetrieveModelMixin, UpdateModelMixin, DestroyModelMixin
# Create your views here.
class EmployeeList(GenericAPIView,ListModelMixin, CreateModelMixin):
    queryset = Empoloyee.objects.all()
    serializer_class = EmployeeSerializer
    def get(self, request, *args, **kwargs ):
        return self.list(request, *args, **kwargs)

    def post(self,request, *args, **kwargs):
        return self.create(request, *args, **kwargs)
    
    
class Employee_update_delete_retrive(GenericAPIView, RetrieveModelMixin, UpdateModelMixin, DestroyModelMixin):
    queryset = Empoloyee.objects.all()
    serializer_class = EmployeeSerializer


    def put(self, request, *args, **kwargs):
        return self.update(request, *args, **kwargs)

    def delete(self, request, *args, **kwargs):
        return self.destroy(request, *args, **kwargs)
    
    def get(self, request, *args, **kwargs):
        return self.retrieve(request, *args, **kwargs)