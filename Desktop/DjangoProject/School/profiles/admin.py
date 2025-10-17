from django.contrib import admin
from .models import profiles

class profilesAdmin(admin.ModelAdmin):
    list_display=("id","std_name","stu_fname","stu_dob","stu_code")
    
admin.site.register(profiles,profilesAdmin)

 