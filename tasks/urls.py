from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.dashboard),
    path('add/', views.add_task),
    path('update/<int:id>/', views.update_task),
]
