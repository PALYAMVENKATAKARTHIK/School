from django.db import models

class RouteVehicle(models.Model):
    name = models.CharField(max_length=100)
    driver = models.CharField(max_length=100)
    capacity = models.IntegerField()
    Route_name=models.PositiveIntegerField() 
    distance=models.PositiveIntegerField()
    price=models.PositiveIntegerField()
    def __str__(self):
        return self.name
class meta:
    verbose_name="RouteVehicle"
    verbose_name_plural="RouteVehicles"
    
