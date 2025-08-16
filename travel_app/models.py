from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Destination(models.Model):
    STATUS_CHOICES = [
        ('Visited', 'Visited'),
        ('Not Visited', 'Not Visited'),
    ]
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    Destination_Name=models.CharField(max_length=100)
    Description=models.CharField(max_length=200,null=True)
    Price=models.IntegerField()
    Image=models.ImageField(upload_to='media')
    Status=models.CharField(max_length=50,choices=STATUS_CHOICES, default='Not Visited')
    Date=models.DateField(auto_now_add=True)