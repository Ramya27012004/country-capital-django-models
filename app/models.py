from django.db import models

# Create your models here.
class Country(models.Model):
    cid=models.IntegerField(max_length=10,primary_key=True)
    cname=models.CharField(max_length=100)
class Capital(models.Model):
    cid=models.OneToOneField(Country,on_delete=models.CASCADE)
    cpname=models.CharField(max_length=100)
    cpid=models.IntegerField(max_length=10,primary_key=True)
    