from django.urls import path
from rooms.views import room, rooms_list, basepage, roomType, roomsEdit, roomsType_list

urlpatterns = [
   
    path('', room, name='room'),
    path('roomType', roomType, name='roomType'),
    path('rooms/templates/rooms_list', rooms_list, name='rooms_list'),
    path('rooms/templates/roomsType_list', roomsType_list, name='roomsType_list'),
    path('roomsEdit/<int:room_id>', roomsEdit),
    path('base', basepage)
]