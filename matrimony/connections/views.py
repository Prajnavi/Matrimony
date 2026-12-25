from django.shortcuts import render, get_object_or_404, redirect
from user_profile.models import MatrimonialProfile
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Intrest, Blockeduser, PartnerPreference
from authen.models import CustomUser
from django.db.models import Q
from .models import Report
from .forms import ReportForm, PartnerPreferenceForm
from authen.views import fetch_img


# Create your views here.

@login_required(login_url='login_')
def send_intrest(request, pk):
    if request.method == 'POST':
        profile = get_object_or_404(MatrimonialProfile, id=pk)
        receiver = profile.user
        if receiver == request.user:
            messages.error(request, "You cannot send intrest to yourself")

        elif Blockeduser.objects.filter(Q(blocker = request.user, blocked = receiver) | Q(blocker  = receiver, blocked = request.user)).exists():
            messages.error(request, "You cannot send intrest to this user")

        elif Intrest.objects.filter(sender = request.user, receiver = receiver).exists():
            messages.warning(request, 'You have already sent intrest')

        else:
            Intrest.objects.create(sender =request.user, receiver = receiver)
            messages.success(request, "Intrest Sent Successfully!")
        return redirect('profile_details', pk=pk)
    return redirect('browse_profiles')

@login_required(login_url='login_')
def received_intrests(request):
    pro_img = fetch_img(request)
    intrests = Intrest.objects.filter(receiver = request.user).select_related('sender')
    return render(request, 'received_intrest.html', {"intrests":intrests, "pro_img" : pro_img})


@login_required(login_url="login_")
def respond_intrest(request, pk):
    if request.method == 'POST':
        intrest = get_object_or_404(Intrest, id=pk, receiver = request.user)
        action = request.POST.get('action')
        if intrest.status != 'Pending':
            messages.warning(request, "This intrest has already been proccessed")
        elif action == 'accept':
            intrest.status = 'Accepted'
            intrest.save()
            messages.success(request, "Intrest Accepted Successfully")
        elif action == 'reject':
            intrest.status = 'Rejected'
            intrest.save()
            messages.success(request, 'Intrest Rejected')
    return redirect('received_intrests')

@login_required(login_url='login_')
def sent_intrests(request):
    pro_img = fetch_img(request)
    intrests = Intrest.objects.filter(sender = request.user).select_related('receiver')
    return render(request, 'sent_intrests.html', {"intrests":intrests, "pro_img":pro_img})

@login_required(login_url='login_')
def block_user(request, pk):
    if request.method =='POST':
        user_to_block = get_object_or_404(CustomUser, id= pk)

        if user_to_block == request.user:
            messages.error(request, "Ypu cannot block Yourself")
        else:
            Blockeduser.objects.get_or_create(blocker = request.user, blocked =user_to_block)
            messages.success(request, "User blocked successfully")
    return redirect('browse_profiles')

@login_required(login_url='login_')
def unblock_user(request, pk):
    if request.method == 'POST':
        block_user = get_object_or_404(Blockeduser, id=pk, blocker = request.user)
        block_user.delete()
        messages.success(request, 'User unblocked Successfully')
    return redirect('blocked_users')

@login_required(login_url='login_')
def blocked_users(request):
    pro_img = fetch_img(request)
    blocked_list = Blockeduser.objects.filter(blocker =request.user).select_related("blocked")
    return render(request, 'blocked_users.html', {"blocked_list":blocked_list, "pro_img":pro_img})

@login_required(login_url='login_')
def report_profile(request,pk):
    pro_img = fetch_img(request)
    profile = get_object_or_404(MatrimonialProfile,id=pk,is_active=True)
    reported_user = profile.user
    # User cannot report themselves
    if reported_user == request.user:
        messages.error(request,"You cannot report your own profile.")
        return redirect('browse_profiles')
    # Check blocking relationship
    is_blocked = Blockeduser.objects.filter(
        Q(blocker = request.user, blocked= reported_user) |
        Q(blocker=reported_user, blocked= request.user)
    ).exists() 
    if is_blocked:
        messages.error(request,"You cannot report this profile.")
    if request.method == "POST":
        # Prevent duplicate pending reports
        already_reported = Report.objects.filter(
            reporter = request.user,
            reported_user = reported_user,
            status = 'Pending'
        ).exists()
        if already_reported:
            messages.warning(request,"You have already reported this profile.")
            return redirect('profile_details',pk=pk)
        form = ReportForm(request.POST)
        if form.is_valid():
            report = form.save(commit=False)
            # Assign users securely from the logged-in session
            report.reporter = request.user
            report.reported_user = reported_user
            report.save()
            messages.success(request,"Profile reported successfully.")
            return redirect('profile_details',pk=pk)
    else:
        form = ReportForm()
    return render(request,'report_profile.html',{'form':form,'profile':profile, "pro_img":pro_img})

@login_required(login_url='login_')
def partner_preference(request):
    pro_img = fetch_img(request)
    prefrence, created = PartnerPreference.objects.get_or_create(user = request.user)
    if request.method == 'POST':
        form = PartnerPreferenceForm(request.POST, instance=prefrence)
        if form.is_valid():
            form.save()
            messages.success(request, "Partner preference Saved Successfully")
            return redirect('matches')
    else:
        form =PartnerPreferenceForm(instance=prefrence)
    return render(request, 'partner_preference.html', {"form": form, "pro_img":pro_img}) 

from datetime import date, timedelta 
import calendar 
def subtract_years(value, years): 
    try: 
        return value.replace(year=value.year - years) 
    except ValueError: 
        last_day = calendar.monthrange( value.year - years, value.month)[1] 
        return value.replace( year=value.year - years, day=last_day) 
@login_required(login_url='login_')
def matches(request): 
    pro_img = fetch_img(request)
    preference, created = PartnerPreference.objects.get_or_create(user=request.user) 
    today = date.today() 
    latest_dob = subtract_years(today,preference .min_age) 
    earliest_dob = subtract_years( today, preference.max_age + 1) + timedelta(days=1) 
    profiles = MatrimonialProfile.objects.filter( is_active=True, user__date_of_birth__range=(earliest_dob,latest_dob)).exclude( user=request.user).select_related( 'user').prefetch_related( 'user__proimagemodel')
    if preference.preferred_gender != 'Any': 
        profiles = profiles.filter(user__gender=preference.preferred_gender)
    if preference.religion != 'Any': 
        profiles = profiles.filter(religion=preference.religion)
    if preference.marital_status != 'Any': 
        profiles = profiles.filter(matrial_status= preference.marital_status) 
    if preference.city: 
        profiles = profiles.filter(city__icontains =preference.city)  
    blocked_by_me = Blockeduser.objects.filter(blocker=request.user).values_list('blocked_id', flat=True)
    blocked_me = Blockeduser.objects.filter(blocked=request.user).values_list('blocker_id', flat=True)
    profiles = profiles.exclude(user_id__in=blocked_by_me).exclude(user_id__in=blocked_me)
    return render(request,'matches.html', {'profiles': profiles,'preference': preference, 'pro_img':pro_img}) 
