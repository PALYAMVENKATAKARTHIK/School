from django.db import models


class profiles(models.Model):
    std_name=models.CharField(max_length=50)
    stu_fname=models.CharField(max_length=50)
    stu_age=models.IntegerField()
    stu_dob=models.DateTimeField()
    stu_code=models.IntegerField()
    
    def __str__(self):
        return self.std_name
    def meta():
        verbose_name="profile"
        verbose_name_plural="profiles"
    