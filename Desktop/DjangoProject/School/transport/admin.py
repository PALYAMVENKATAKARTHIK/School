from django.contrib import admin
from .models import RouteVehicle

class  RouteVehicleAdmin(admin.ModelAdmin):
    list_display=("id","name","driver","capacity" ,"Route_name","distance","price")
    
admin.site.register(RouteVehicle,RouteVehicleAdmin)