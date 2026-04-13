"""
URL configuration for hotel_mgt_system project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from rooms.views import room, rooms_list, basepage, roomType, roomsEdit, roomsType_list

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', room, name='room'),
    path('roomType', roomType),
    path('rooms/templates/rooms_list', rooms_list, name='rooms_list'),
    path('rooms/templates/roomsType_list', roomsType_list, name='roomsType_list'),
    path('roomsEdit/<int:room_id>', roomsEdit),
    path('base', basepage)
]

