from django.shortcuts import render, redirect, HttpResponse, get_object_or_404
from .forms import RegisterForm, UpdateForm, ProImageForm
# from django.contrib.auth.models import User
from .models import CustomUser
from django.contrib.auth import login, logout, get_user_model
from django.contrib.auth.forms import AuthenticationForm, PasswordChangeForm
from .models import ProImageModel
from django.contrib import messages
from user_profile.models import MatrimonialProfile
from django.contrib.auth.decorators import login_required
# Create your views here.

def fetch_img(request):
    return get_object_or_404(ProImageModel, user = request.user)

User = CustomUser
# User = get_user_model
def login_(request):
    if request.user.username:
        return redirect('home')
    else:
        form = AuthenticationForm()
        if request.method == "POST":
            form_data = AuthenticationForm(request, data= request.POST)
            if form_data.is_valid():
                user = form_data.get_user()
                login(request, user)
                messages.success(request, 'User Logged Successfully ')
                # if get_object_or_404(MatrimonialProfile, user=request.user):
                return redirect('home')
            else:
                messages.error(request, 'User Credential is Invalid ')
                return redirect(login_)
        return render(request, 'login_.html', {"form":form})

def register(request):
    form = RegisterForm()
    if request.method == 'POST':
        form_data = RegisterForm(request.POST)
        if form_data.is_valid():
            # a = User.objects.create_user(form_data)
            user = form_data.save()
            ProImageModel.objects.create(user = user)
            return redirect('login_')
        else:
            return redirect('register')
    return render(request, 'register.html', {"form":form})

def logout_(request):
    logout(request)
    return redirect('login_')

def profile(request):
    pro_img = fetch_img(request)
    profile = MatrimonialProfile.objects.filter(user =request.user).first()
    # print(pro_img)
    return render(request, 'profile.html', {"pro_img":pro_img, "profile" :profile})

@login_required(login_url='login_')
def update(request):
    pro_img = fetch_img(request)
    form =  UpdateForm(instance = request.user)
    pro_form = ProImageForm()
    if request.method == 'POST':
        form = UpdateForm(request.POST, instance=request.user)
        pro_form = ProImageForm(request.POST, request.FILES, instance=pro_img) #!
        if form.is_valid() and pro_form.is_valid():
            form.save()
            pro_form.save()
            return redirect('profile')
    return  render(request, 'update.html', {"form":form, "pro_form":pro_form, "pro_img":pro_img})

@login_required(login_url='login_')
def reset_password(request):
    pro_img = fetch_img(request)
    form =  PasswordChangeForm(request.user)
    if request.method =='POST':
        form = PasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            form.save()
            return redirect('login_')
    return render(request, 'reset_password.html', {'form':form, "pro_img":pro_img})

def  forget_password(request):
    if request.method == 'POST':
        if 'username' in request.POST:
            global username
            username = request.POST['username']
            try:
                u =  User.objects.get(username = username)
                # messages
                return render(request, 'forget_password.html', {"new":True, "username":username})
            except:
                messages.error(request, 'User doesnot exists')
                return redirect('forget_password')
        if 'new_pass' in request.POST:
            new_pass = request.POST['new_pass']
            conf_pass = request.POST['conf_pass']

            if new_pass != conf_pass:
                messages.error("Confirm Password Failed")
                return redirect('forget_password')

            user = User.objects.get(username =username)

            if user.check_password(new_pass):
                messages.error("You entered old password")
                return redirect('login_')

            user.set_password(new_pass)
            user.save()
            return redirect('login_')
    return render(request, 'forget_password.html')
