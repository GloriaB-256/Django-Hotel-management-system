from django import forms
from rooms.models import Room, RoomType



class RoomForm(forms.ModelForm):
    class Meta:
        model = Room
        fields = "__all__"
        error_messages = {
            'room_number': {'required':"Hey, you forgot the room number !"},
            'room_type': {'required':"Oops! you didn't add the room type "}
        }

class RoomTypeForm(forms.ModelForm):
    class Meta:
        model = RoomType
        fields = ['name', 'price']
        error_messages = {
            'name':{ 'required':'Please enter the name of the room type'},
            'price':{'required':'Seems like you have forgotten to add the price!'}
        }