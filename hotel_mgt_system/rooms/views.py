from django.shortcuts import render, redirect
from rooms.models import Room, RoomType
from .forms import RoomForm, RoomTypeForm

# Create your views here.
def room(request):
    if request.method == 'POST':
        form = RoomForm(request.POST)
        
        if form.is_valid():
            form.save()
            return redirect('/')
    else:
        form = RoomForm()
    return render(request, 'rooms.html', {'form': form})

def roomType(request):
    if request.method == 'POST':
        form = RoomTypeForm(request.POST)
        
        if form.is_valid():
            form.save()
            return redirect('/')
    else:
        form = RoomTypeForm()
    return render(request, 'roomType.html', {'form': form})

  
def rooms_list(request):
    all_rooms = Room.objects.all()
 
    context = {
        'rooms': all_rooms
    }
    return render(request, 'rooms_list.html', context)

def roomsType_list(request):
    room_type = RoomType.objects.all()
 
    context = {
        'roomType': room_type
    }
    return render(request, 'roomsType_list.html', context)

def roomsEdit(request, room_id):
    rooms = Room.objects.get(room_id)
    if request.method == 'POST':
        form = RoomForm(request.POST, instance=rooms)
        
        if form.is_valid():
            form.save()
            return redirect('/')
    else:
        form = RoomForm(instance=rooms)
    return render(request, 'rooms.html', {'form': form})

    return render(request, 'rooms.html')


def basepage(request):
    return render(request, 'base.html')



