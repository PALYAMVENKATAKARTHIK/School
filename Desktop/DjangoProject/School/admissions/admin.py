from django.contrib import admin
from .models import Admission
class AdmissionAdmin(admin.ModelAdmin):
    list_display = [
        'Name', 
        'father_Name', 
        'Age', 
        'dob', 
        'fees', 
        'Status', 
        'date', 
        'time', 
        'date_time', 
        'Email', 
        'web_link', 
        'fees'
    ]
admin.site.register(Admission,AdmissionAdmin)