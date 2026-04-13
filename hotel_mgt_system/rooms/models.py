from django.db import models

# Create your models here.
class RoomType(models.Model):
    name = models.CharField(max_length=10, unique=True)
    price = models.IntegerField()

    def __str__(self):
        return self.name

class Room(models.Model):
    room_number = models.CharField(max_length=7, unique=True)
    room_type = models.ForeignKey(RoomType, on_delete=models.CASCADE)
    status = models.CharField(max_length=15, default='available')

