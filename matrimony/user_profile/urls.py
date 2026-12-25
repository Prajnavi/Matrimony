from django.urls import path
from .views import *

urlpatterns = [
    path('create_profile/', create_profile, name='create_profile'),
    path('update_profile/', update_profile, name ='update_profile'),
    path("toggle_profile_visibility/", toggle_profile_visibility, name="toggle_profile_visibility")
]