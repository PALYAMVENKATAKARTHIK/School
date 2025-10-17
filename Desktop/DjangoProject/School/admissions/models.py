from django.db import models
class Admission(models.Model):
    Name = models.CharField(max_length=100)
    father_Name = models.CharField(max_length=100)
    Age = models.IntegerField()
    dob = models.DateField()
    fees = models.DecimalField(max_digits=10, decimal_places=2)
    Status = models.BooleanField()
    date = models.DateField()
    time = models.TimeField()
    date_time = models.DateTimeField()
    Email = models.EmailField()
    web_link = models.URLField()
    fees = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.Name

    class Meta:
        verbose_name = "admission"
        verbose_name_plural = "admissions"
