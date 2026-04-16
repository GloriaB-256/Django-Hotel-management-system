from django.db import models

# Create your models here.
class MonthlyReport(models.Model):
    month = models.DateField()
    total_income = models.DecimalField(max_digits=10, decimal_places=2)
    total_bookings = models.IntegerField()