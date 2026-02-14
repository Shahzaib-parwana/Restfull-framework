from rest_framework import serializers
from .models import *

class CompanyesSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=100)
    address = serializers.CharField(max_length=200)
    company_type = serializers.CharField(max_length=20)
    
    
    def create(self, validated_data):
        return Companyes.objects.create(**validated_data)
    
    
    def update(self, instance,validated_data):
        instance.name = validated_data.get('name', instance.name)
        instance.address = validated_data.get('address', instance.address)
        instance.company_type = validated_data.get('company_type',instance.company_type)
        instance.save()
        return instance 