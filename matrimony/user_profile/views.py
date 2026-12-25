from django.shortcuts import render, redirect, get_object_or_404
from .forms import MatrimonialProfileForm
from django.contrib import messages
from .models import MatrimonialProfile
from django.contrib.auth.decorators import login_required
from authen.views import fetch_img

# Create your views here.

@login_required(login_url='login_')
def create_profile(request):
    pro_img = fetch_img(request)
    profile = MatrimonialProfile.objects.filter(user =request.user).first()
    if profile:
        messages.error(request, 'User data already exists')
        return redirect('update_profile')
    if request.method == 'POST':
        form = MatrimonialProfileForm(request.POST)
        if form.is_valid():
            matrimonial_profile = form.save(commit=False)
            matrimonial_profile.user = request.user
            matrimonial_profile.save()
            messages.success(request, 'Details saved Successfully')
            return redirect('home')
        else:
            messages.error(request, 'Please enter correct details')
            return redirect('create_profile')
    else:
        form = MatrimonialProfileForm()
    return render(request, 'create_profile.html', {'form':form, "pro_img":pro_img})

@login_required(login_url='login_')
def update_profile(request):
    pro_img = fetch_img(request)
    try:
        profile = MatrimonialProfile.objects.get(user = request.user)
    except:
        messages.error(request, 'Your Matrimony Profile does not exists.')
        return redirect('create_profile')
    if request.method == 'POST':
        form = MatrimonialProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = MatrimonialProfileForm(instance=profile)
    return render(request, 'update_profile.html', {'form':form, "pro_img":pro_img})

@login_required(login_url='login_')
def  toggle_profile_visibility(request):
    if request.method == 'POST':
        # profile = get_object_or_404(MatrimonialProfile, user = request.user)
        # print(profile)
        try:
            profile = MatrimonialProfile.objects.get(user = request.user)
        except:
            messages.error(request,'Please create yours Matrimony Account.')
            return redirect('create_profile')
        profile.is_active = not profile.is_active
        profile.save()
        if profile.is_active:
            messages.success(request, "Your profile is now available")
        else:
            messages.error(request, "Your profile is now hidden")
    return redirect('home')