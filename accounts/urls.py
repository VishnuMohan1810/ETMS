from django.urls import path
from accounts import views

urlpatterns = [
    path('', views.login_view),
    path('register/', views.register),
    path('approve/', views.approve_employees),
    path('logout/', views.logout_view)
]
