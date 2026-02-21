from django.shortcuts import render, get_object_or_404, redirect
from .forms import amar_bar_form, amar_user_form
from account_app.models import Profile, Bar
# Create your views here.

def amar_page(request):
    user = False
    if request.user.is_authenticated:
        user = request.user
    return render(request, 'amar_app/amar.html' , {'user': user})

def amar_user(request):
    user = False
    if request.user.is_authenticated:
        user = request.user
    profile = Profile.objects.all()
    profile = profile.filter(modir=False)
    form = amar_user_form(request.POST)
    if request.method == 'POST':
        if form.is_valid():
            ostan = form.cleaned_data['ostan']
            karbar = form.cleaned_data['karbar']
            mashines = form.cleaned_data['mashines']
            active = form.cleaned_data['active']
            meli_code = form.cleaned_data['meli_code']
            phone = form.cleaned_data['phone']

            if karbar == 'متصدی' :
                profile = profile.filter(motesadi=True)
            elif karbar == 'راننده':
                profile = profile.filter(ranande=True)
            else:
                profile = profile.filter(modir=False)
            if ostan:
                profile = profile.filter(ostan=ostan)
            if meli_code:
                profile = profile.filter(meli_code=meli_code)
            if phone:
                profile = profile.filter(phone=phone)
            if mashines :
                profile = profile.filter(mashine=mashines)
            if active == 'فعال' :
                profile = profile.filter(active=True)
            if active == 'غیر فعال' :
                profile = profile.filter(active=False)


    count = len(profile)

    return render(request, 'amar_app/amar_user.html', {"form": form, 'profile': profile, 'count': count, 'user': user})


def amar_bar(request):
    user = False
    if request.user.is_authenticated:
        user = request.user
    bar = Bar.objects.all()

    form = amar_bar_form(request.POST)
    if request.method == 'POST':
        if form.is_valid():
            mabda = form.cleaned_data['mabda']
            maghsad = form.cleaned_data['maghsad']
            mashine = form.cleaned_data['mashines']
            max_hazine = form.cleaned_data['max_hazine']
            min_hazine = form.cleaned_data['min_hazine']
            jens = form.cleaned_data['jens']
            if mabda:
                bar = bar.filter(mabda=mabda)
            if maghsad:
                bar = bar.filter(maghsad=maghsad)
            if mashine:
                bar = bar.filter(Mashine__in=[mashine])
            if max_hazine:
                bar = bar.filter(hazine__lte=max_hazine)
            if min_hazine:
                bar = bar.filter(hazine__gte=min_hazine)
            if jens:
                bar = bar.filter(jens=jens)

    count = len(bar)
    return render(request, 'amar_app/amar_bar.html', {"form": form, 'bar': bar, 'count': count, 'user': user})


def user_data(request, pk):
    user = False
    if request.user.is_authenticated:
        user = request.user
    profile = get_object_or_404(Profile, pk=pk)
    return render(request, 'amar_app/user_data.html', {"profile": profile, 'user': user})


def is_active(request, pk):
    if not request.user.is_authenticated:
        return redirect('home_app:home')
    if not request.user.profile.modir:
        return redirect('home_app:home')
    profile = get_object_or_404(Profile, pk=pk)
    if profile.active:
        profile.active = False
        profile.save()
        return redirect('amar_app:user_data', pk=pk)
    else:
        profile.active = True
        profile.save()
        return redirect('amar_app:user_data', pk=pk)