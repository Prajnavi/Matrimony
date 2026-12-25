from django.urls import path
from .views import *

urlpatterns = [
    path('home/', home, name='home'),
    path('browse_profiles/', browse_profiles, name='browse_profiles'),
    path('profile_details/<int:pk>', profile_details, name="profile_details"),
]