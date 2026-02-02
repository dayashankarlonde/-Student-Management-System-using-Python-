from django.db import models
from django.utils import timezone

# Create your models here.
class Productlist(models.Model):
    pid =models.IntegerField(primary_key=True)
    pname=models.CharField(max_length=20)         #CharField and textfield both are same
    price=models.FloatField()
    pimg=models.ImageField()

class Meta:
    db_table = "productlist"
