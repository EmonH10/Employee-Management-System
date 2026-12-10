from django.db import models

# Create your models here.

class Employee(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    salary = models.IntegerField()
    role = models.CharField(max_length=50)
    address = models.CharField(max_length=100) 

    def __str__(self):
        return self.name
    
