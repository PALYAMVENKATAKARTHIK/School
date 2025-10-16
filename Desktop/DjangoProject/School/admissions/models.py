from django.db import models


class Admission(models.Model):
    std_name=models.CharField(max_length=50)
    stu_fname=models.CharField(max_length=50)
    stu_age=models.IntegerField()
    stu_dob=models.DateTimeField()
    stu_fees=models.DecimalField(max_digits=5,decimal_places=2)
    stu_active=models.BooleanField(default=True)
    cr_date=models.DateTimeField(auto_now_add=True)
    cr_time=models.TimeField(auto_now_add=True)
    cr_date_time=models.DateTimeField(auto_now_add=True)
    stu_email=models.EmailField()
    stu_web_link=models.URLField()
    fees=models.PositiveIntegerField()
    def __str__(self):
        return self.std_name
    class meta():
        verbose_name="admission"
        verbose_name_plural="admissions"
    