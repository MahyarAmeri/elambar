from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from .models import Bar, Profile, Mashine, Ostan, Shahr,Jens, Report
from .forms import register_ranandeForm, register_motesadiForm, loginForm, barForm, filter_barForm, reportForm, edit_passwordForm, edit_ostan_form

# Create your views here.

def register_ranande(request):
    user = False
    if request.user.is_authenticated:
        user = request.user
    if request.user.is_authenticated == True:
        if request.user.profile.ranande:
            return redirect('account_app:page_ranande')
        logout(request)
    form = register_ranandeForm(request.POST)
    if request.method == 'POST':
        if form.is_valid():
            meli_code = form.cleaned_data['meli_code']
            phone = form.cleaned_data['phone']
            fname = form.cleaned_data['fname']
            lname = form.cleaned_data['lname']
            if len(phone) < 11 or len(phone) > 11 or phone[0:2] != "09":
                eror_phone = True
                return render(request, 'account_app/register_ranande.html',
                              context={'form': form, 'eror_phone': eror_phone, 'user': user})
            print("ok")
            if len(meli_code) < 10 or len(meli_code) > 10:
                eror_meli = True
                return render(request, 'account_app/register_ranande.html',
                              context={'form': form, 'eror_meli': eror_meli, 'user': user})
            Us = User.objects.create_user(username=phone, password=meli_code, first_name=fname, last_name=lname)
            mashine2 = form.cleaned_data['mashine']
            mashine = Mashine.objects.get(name=mashine2)
            Profile.objects.create(user=Us, mashine=mashine, meli_code=meli_code, phone=phone, ranande=True)
            login(request, Us)
            return redirect('account_app:page_ranande')

    return render(request, 'account_app/register_ranande.html', context={'form': form, 'user': user})


def register_motesadi(request):
    user = False
    if request.user.is_authenticated:
        user = request.user
    if request.user.is_authenticated == True:
        return redirect('home_app:home')
    form = register_motesadiForm(request.POST)
    if request.method == 'POST':
        print("!")
        if form.is_valid():
            print("2")
            meli_code = form.cleaned_data['meli_code']
            phone = form.cleaned_data['phone']
            fname = form.cleaned_data['fname']
            lname = form.cleaned_data['lname']
            check = False
            for i in phone:
                if not i.isdigit():
                    check = True
            if len(phone)<11 or len(phone)>11 or phone[0:2] != "09" or check:
                eror_phone = True
                return render(request, 'account_app/register_motesadi.html', context={'form': form, 'eror_phone': eror_phone, 'user': user})
            check = False
            for i in meli_code:
                if not i.isdigit():
                    check = True
            if len(meli_code)<10 or len(meli_code)>10 or check:
                eror_meli = True
                return render(request, 'account_app/register_motesadi.html', context={'form': form, 'eror_meli': eror_meli, 'user': user})
            Us = User.objects.create_user(username=phone, password=meli_code, first_name=fname, last_name=lname)
            Profile.objects.create(user=Us, meli_code=meli_code, phone=phone, motesadi=True)
            login(request, Us)
            return redirect('account_app:page_motesadi')

    return render(request, 'account_app/register_motesadi.html', context={'form': form, 'user': user})


def login_ranande(request):
    user = False
    if request.user.is_authenticated:
        user = request.user
    if request.user.is_authenticated == True:
        if request.user.profile.ranande:
            return redirect('account_app:page_ranande')
        logout(request)
    form = loginForm(request.POST)
    eror = False
    if request.method == 'POST':
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(username=username, password=password)
            if user is not None and user.profile.ranande:
                login(request, user)
                return redirect('account_app:page_ranande')
            elif user is not None and user.profile.modir:
                login(request, user)
                return redirect('amar_app:amar_page')
            else:
                eror = True
                return render(request, 'account_app/login_ranande.html', context={'form': form, 'eror': eror, 'user': user})

    return render(request, 'account_app/login_ranande.html', context={'form': form, 'eror': eror, 'user': user})


def login_motesadi(request):
    user = False
    if request.user.is_authenticated:
        user = request.user
    if request.user.is_authenticated == True:
        if request.user.profile.motesadi:
            return redirect('account_app:page_motesadi')
        logout(request)
    form = loginForm(request.POST)
    eror = False
    if request.method == 'POST':
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(username=username, password=password)
            if user is not None and user.profile.motesadi:
                login(request, user)
                return redirect('account_app:page_motesadi')
            elif user is not None and user.profile.modir:
                login(request, user)
                return redirect('amar_app:amar_page')
            else:
                eror = True
                return render(request, 'account_app/login_motesadi.html', context={'form': form, 'eror': eror, 'user': user})

    return render(request, 'account_app/login_motesadi.html', context={'form': form, 'eror': eror, 'user': user})


def logout_user(request):
    logout(request)
    return redirect('home_app:home')


def page_ranande(request):
    user = False
    if request.user.is_authenticated:
        user = request.user
    if request.user.is_authenticated == False:
        return redirect('home_app:home')
    if request.user.profile.ranande == False:
        return redirect('home_app:home')
    if request.user.profile.ranande:
        profile = Profile.objects.get(user=request.user)
        mashine = profile.mashine.name
        form = filter_barForm(request.POST)
        if request.method == 'POST':
            if form.is_valid():
                mabda = form.cleaned_data['mabda']
                maghsad = form.cleaned_data['maghsad']
                if mabda and maghsad:
                    bars = Bar.objects.filter(mabda=mabda, maghsad=maghsad, Mashine__name__in=[mashine])
                else:
                    bars = Bar.objects.filter(Mashine__name__in=[mashine])
        else:
            bars = Bar.objects.filter(Mashine__name__in=[mashine])
        return render(request, 'account_app/page_ranande.html', context={'profile': profile, 'bars': bars, 'form': form, 'user': user})


def page_motesadi(request):
    user = False
    if request.user.is_authenticated:
        user = request.user
    if request.user.is_authenticated == False:
        return redirect('home_app:home')
    if request.user.profile.motesadi == False:
        return redirect('home_app:home')
    if request.user.profile.motesadi:
        profile = Profile.objects.get(user=request.user)
        bars = Bar.objects.filter(motesadi=profile)
        return render(request, 'account_app/page_motesadi.html', context={'profile': profile, 'bars': bars, 'user': user})



def elam_bar(request):
    user = False
    if request.user.is_authenticated:
        user = request.user
    if request.user.is_authenticated == False:
        return redirect('home_app:home')
    if request.user.profile.motesadi == False:
        return redirect('home_app:home')
    form = barForm(request.POST)
    if request.method == 'POST':
        if form.is_valid():
            mabda = form.cleaned_data['mabda']
            maghsad = form.cleaned_data['maghsad']
            vazn = form.cleaned_data['vazn']
            jens = form.cleaned_data['jens']
            hazine = form.cleaned_data['hazine']
            text = form.cleaned_data['text']
            mashines = form.cleaned_data['mashines']
            ba = Bar.objects.create(mabda=mabda, maghsad=maghsad, jens=jens, motesadi=request.user.profile, vazn=vazn, hazine=hazine, text=text)
            for i in mashines:
                ba.Mashine.add(i)
            return redirect('account_app:page_motesadi')
    profile = Profile.objects.get(user=request.user)
    return render(request, 'account_app/elam_bar.html', context={'form': form, 'user': user})



def delete_user(request, pk):
    if request.user.is_authenticated == False:
        return redirect('home_app:home')
    if request.user.profile.modir == False or request.user.profile.id != pk:
        return redirect('home_app:home')
    profile = get_object_or_404(Profile, pk=pk)
    profile.user.delete()
    return redirect('amar_app:amar_user')


def report(request, pk):
    user = False
    if request.user.is_authenticated:
        user = request.user
    if request.user.is_authenticated == False:
        return redirect('home_app:home')
    reported = Profile.objects.get(id=pk)
    if request.user.profile.motesadi == reported.motesadi:
        return redirect('home_app:home')
    eror = False
    form = reportForm(request.POST)
    if request.method == 'POST':

        if form.is_valid():
            description = form.cleaned_data['description']
            report = Report.objects.filter(reported=reported, reporter=request.user.profile).exists()
            if report:
                eror = True
            else:
                Report.objects.create(reported=reported, reporter=request.user.profile, description=description)
                reported.count_report +=1
                reported.save()
                if request.user.profile.motesadi:
                    return redirect('account_app:page_motesadi')
                return redirect('account_app:page_ranande')

    return render(request, 'account_app/report.html', context={'form': form, 'reported': reported, 'eror': eror, 'user': user})


def report_chek(request):
    user = False
    if request.user.is_authenticated:
        user = request.user
    if request.user.is_authenticated == False:
        return redirect('home_app:home')
    if request.user.profile.modir == False:
        return redirect('home_app:home')
    reports = Report.objects.filter(chek=False)
    count = len(reports)
    return render(request, 'account_app/report_chek.html', context={'reports': reports, 'count': count, 'user': user})


def pishnahadi(request, pk):
    user = False
    if request.user.is_authenticated:
        user = request.user
    if request.user.is_authenticated == False:
        return redirect('home_app:home')
    if request.user.profile.motesadi == False:
        return redirect('home_app:home')
    bar = Bar.objects.get(id=pk)
    ostan = bar.maghsad
    mashines = bar.Mashine.all()
    ranande = Profile.objects.filter(ostan=ostan, mashine__in=mashines)

    return render(request, 'account_app/pishnahadi.html', {'ranande': ranande, 'user': user})


def edit_password(request):
    user = False
    if request.user.is_authenticated:
        user = request.user
    if request.user.is_authenticated == False:
        return redirect('home_app:home')
    form = edit_passwordForm(request.POST)
    len_eror = False
    eror = False
    if request.method == 'POST':
        if form.is_valid():
            password = form.cleaned_data['password']
            password2 = form.cleaned_data['password2']
            if len(password) < 8 or  len(password)>10:
                len_eror = True
            elif password != password2:
                eror = True
            else:
                us = request.user
                us.set_password(password)
                us.save()
                login(request, us)
                if request.user.profile.motesadi:
                    return redirect('account_app:page_motesadi')
                elif request.user.profile.modir:
                    return redirect('amar_app:amar_page')
                elif request.user.profile.ranande:
                    return redirect('account_app:page_ranande')


    return render(request, 'account_app/edit.html', context={'form': form, 'len_eror': len_eror, 'eror': eror, 'user': user})



def delete_account(request):
    if request.user.is_authenticated == False:
        return redirect('home_app:home')

    user = request.user
    user.delete()
    return redirect('home_app:home')

def edit_ostan(request):
    user = False
    if request.user.is_authenticated:
        user = request.user
    if request.user.is_authenticated == False:
        return redirect('home_app:home')
    if request.user.profile.ranande == False:
        return redirect('home_app:home')
    profile = request.user.profile
    form = edit_ostan_form(request.POST)
    sabt = False
    if request.method == 'POST':
        if form.is_valid():
            ostan = form.cleaned_data['ostan']
            profile.ostan = ostan
            profile.save()
            sabt = True

    return render(request, 'account_app/edit_ostan.html', context={'form': form, 'sabt': sabt, 'profile': profile,'user': user})


def bar_delete(request, pk):
    if not request.user.is_authenticated:
        return redirect('home_app:home')
    if request.user.profile.ranande:
        return redirect('account_app:page_ranande')
    bar = get_object_or_404(Bar, pk=pk)
    if bar.motesadi != request.user.profile and request.user.profile.modir == False:
        return redirect('account_app:page_motesadi')
    bar.delete()
    return redirect('account_app:page_motesadi')
