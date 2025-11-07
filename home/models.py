from django.db import models

# Create your models here.
# MVC - Model View Controller

class Contact(models.Model):
    name =  models.CharField(max_length=50)
    email = models.CharField(max_length=70)
    phone = models.CharField(max_length=70)