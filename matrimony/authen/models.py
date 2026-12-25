from django.db import models
from django.contrib.auth.models import User, AbstractUser
from datetime import date
from django.core.exceptions import ValidationError


# Create your models here.

def valid_age(value):
    today = date.today()
    if value > today :
        raise ValidationError("date of Birth cannot be in future")
    age = today.year - value.year
    if (today.month, today.day) < (value.month, value.day):
        age -= 1
    if age < 18:
        raise ValidationError("You must be at least 18 years old to register")

class CustomUser(AbstractUser):
    age = models.PositiveIntegerField()
    phone_number =  models.CharField(max_length=15, blank=True)
    date_of_birth = models.DateField(null=True, blank=True , validators=[valid_age])
    gender = models.CharField(max_length=10, blank=True)

class ProImageModel(models.Model):
    user =  models.OneToOneField('authen.CustomUser', on_delete=models.CASCADE)
    pro_img = models.ImageField(upload_to='profile/', default='default.jpg')