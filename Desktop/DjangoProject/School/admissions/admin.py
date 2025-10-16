from django.contrib import admin
from .models import Admission

class admissionsAdmin(admin.ModelAdmin):
    list_display=("id",'stu_fname','stu_age','stu_dob','stu_fees','stu_active','cr_date','cr_time','cr_date_time',
    'stu_email','stu_web_link','fees')
    
admin.site.register(Admission,admissionsAdmin)