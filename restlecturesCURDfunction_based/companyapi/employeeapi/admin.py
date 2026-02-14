from django.contrib import admin
from .models import *
class CompanyesAdmin(admin.ModelAdmin):
    list_display = ('id','name', 'address', 'company_type')
    search_fields = ('name',)
    list_filter = ('name',)

# Register your models here.

admin.site.register(Companyes, CompanyesAdmin)