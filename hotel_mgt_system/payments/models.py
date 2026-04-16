from django.db import models

# Create your models here.
class Payment(models.Model):
    guest_name = models.CharField(max_length=200, blank=False)
    Paid = models.DecimalField(max_digits=15, decimal_places=2, blank=False)
    payment_type = models. CharField(max_length=50, blank=False)
    payment_date = models.DateTimeField(auto_now_add=True, blank=False)
    room_number = models.CharField(max_length=10, unique=False, blank=False)

    def __str__(self):
        return self.guest_name












