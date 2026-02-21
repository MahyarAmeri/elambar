from django.shortcuts import render, redirect
from .forms import MassageForm, AnswerForm
from .models import Massage
# Create your views here.


def massage(request):
    user = False
    if request.user.is_authenticated:
        user = request.user
    if not request.user.is_authenticated:
        return redirect('home_app:home')
    form = MassageForm(request.POST)
    if request.method == 'POST':
        # text = request.POST.get('content')
        # Massage.objects.create(text=text, profile=request.user.profile)
        if form.is_valid():
            text = form.cleaned_data['text']
            if request.user.profile.count_massage < 4:
                profile = request.user.profile
                profile.count_massage += 1
                profile.save()
                Massage.objects.create(text=text, profile=request.user.profile)
    massages = Massage.objects.filter(profile=request.user.profile).order_by('created')
    profile = request.user.profile
    return render(request, 'massage_app/massage.html', {'massages': massages, 'form': form, 'profile': profile, 'user': user})


def answer(request):
    user = False
    if request.user.is_authenticated:
        user = request.user
    if not request.user.is_authenticated:
        return redirect('home_app:home')
    if request.user.profile.modir == False:
        return redirect('home_app:home')

    form = AnswerForm(request.POST)
    if request.method == 'POST':
        if form.is_valid():
            text = form.cleaned_data['text']
            massage_id = request.POST.get('massage_id')
            ma = Massage.objects.get(id=massage_id)
            ma.reply = text
            ma.save()
            profile = request.user.profile
            profile.count_massage -= 1
            profile.save()
    massages = Massage.objects.filter(reply__isnull=True)
    count = len(massages)
    return render(request, 'massage_app/answer.html', {'massages': massages, 'count': count, 'form': form, 'user': user})