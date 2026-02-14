from django.db import models

# Create your models here.

class Companyes(models.Model):
    company_choice = [
        ('IT','Information Technology'),
        ('HR','Human Resource'),
        ('Finance','Finance')]
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=200)
    company_type = models.CharField(max_length=20, choices=company_choice, default='IT')
    def __str__(self):
        return self.name+"____"+self.company_type


