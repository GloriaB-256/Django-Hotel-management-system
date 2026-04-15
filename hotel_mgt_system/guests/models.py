from django.db import models

# Create your models here.
class Guest(models.Model):
    first_name = models.CharField(max_length=200, blank=False)
    last_name =  models.CharField(max_length=200, blank=False)
    contact = models.CharField(max_length=13, unique=True, blank=False)
    email = models.EmailField(unique=True, blank=False)
    roomType = models.CharField(max_length=10, unique=False, blank=False)
    registered_date = models.DateField(blank=False)
    

    def __str__(self):
        return self.first_name



















