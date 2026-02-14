from django.contrib import admin
from .models import *
# Register your models here.
class EmpoloyeeAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'position', 'salary')
    search_fields = ('name', )
    list_filter = ('position',)
admin.site.register(Empoloyee,EmpoloyeeAdmin)