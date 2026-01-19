from django.shortcuts import render, get_object_or_404, redirect
from .models import Workout
from .forms import WorkoutForm

def home(request):
    workouts = Workout.objects.all()
    return render(request, 'main_app/home.html', {'workouts': workouts})

def workout_detail(request, id):
    workout = get_object_or_404(Workout, id=id)
    return render(request, 'main_app/workout_detail.html', {'workout': workout})

def add_workout(request):
    if request.method == 'POST':
        form = WorkoutForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = WorkoutForm()
    return render(request, 'main_app/workout_form.html', {'form': form})

def edit_workout(request, id):
    workout = get_object_or_404(Workout, id=id)
    if request.method == 'POST':
        form = WorkoutForm(request.POST, instance=workout)
        if form.is_valid():
            form.save()
            return redirect('workout_detail', id=id)
    else:
        form = WorkoutForm(instance=workout)
    return render(request, 'main_app/workout_form.html', {'form': form})

def delete_workout(request, id):
    workout = get_object_or_404(Workout, id=id)
    workout.delete()
    return redirect('home')
