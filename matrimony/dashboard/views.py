from django.shortcuts import render, get_object_or_404, redirect
from user_profile.models import MatrimonialProfile
from django.contrib.auth.decorators import login_required
from connections.models import Intrest
from django.db.models import Q
from connections.models import Blockeduser
from django.contrib import messages
from authen.views import fetch_img

# Create your views here.
@login_required(login_url='login_')
def home(request):
    pro_img = fetch_img(request)
    profile = MatrimonialProfile.objects.filter(user=request.user).first()
    total_profiles = MatrimonialProfile.objects.exclude(user=request.user).count() 
    received_intersts =  Intrest.objects.filter(receiver = request.user).count()
    sent_intrests = Intrest.objects.filter(sender =request.user).count()
    accepted_intrests = Intrest.objects.filter(Q(sender =request.user)| Q(receiver = request.user), status ='Accepted').count()
    context = {
        'profile':profile,
        "total_profiles":total_profiles,
        "received_intersts": received_intersts,
        "sent_intrests":sent_intrests,
        "accepted_intrests":accepted_intrests,
        "pro_img":pro_img
    }
    return render(request, 'home.html',context )

@login_required(login_url='login_')
def browse_profiles(request):
    pro_img = fetch_img(request)
    profiles = MatrimonialProfile.objects.exclude(user= request.user).select_related('user').prefetch_related('user__proimagemodel').exclude(is_active = False)

    blocked_by_me = Blockeduser.objects.filter(blocker = request.user).values_list("blocked_id", flat=True)
    blocked_me = Blockeduser.objects.filter(blocked = request.user).values_list("blocker_id", flat=True)
    profiles = profiles.exclude(user_id__in = blocked_by_me).exclude(user_id__in = blocked_me)

    gender = request.GET.get('gender')
    religion = request.GET.get('religion')
    city = request.GET.get('city')
    marital_status = request.GET.get('marital_status')
    search = request.GET.get('search')
    if gender:
        profiles = profiles.filter(user__gender=gender)
    if religion:
        profiles = profiles.filter(religion=religion)
    if city:
         profiles = profiles.filter(city__icontains=city)
    if marital_status:
        profiles = profiles.filter(marital_status = marital_status)
    if search:
        profiles = profiles.filter(user__firts_name__icontains=search) | profiles.filter(user__last_name__icontains=search)
    return render(request, 'browse_profiles.html', {'profiles':profiles, "pro_img":pro_img})

@login_required(login_url='login_')
def profile_details(request, pk):
    pro_img = fetch_img(request)
    profile = get_object_or_404(MatrimonialProfile.objects.select_related('user'), id=pk , is_active =True)

    is_blocked = Blockeduser.objects.filter(Q(blocker = request.user, blocked= profile.user)| Q(blocker = profile.user, blocked = request.user))
    if is_blocked:
        messages.error(request, "You cannot view this profile")
        return redirect('browse_profiles')
    
    return render(request, 'profile_details.html', {'profile':profile, "pro_img":pro_img })

