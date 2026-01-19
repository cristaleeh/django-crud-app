from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('workout/<int:id>/', views.workout_detail, name='workout_detail'),
    path('workout/add/', views.add_workout, name='add_workout'),
    path('workout/<int:id>/edit/', views.edit_workout, name='edit_workout'),
    path('workout/<int:id>/delete/', views.delete_workout, name='delete_workout'),
]
