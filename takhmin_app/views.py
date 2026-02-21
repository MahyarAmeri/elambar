from django.shortcuts import render
from .forms import TakhminForm
from .models import Takhmin
# Create your views here.


def takhmin(request):
    user = False
    if request.user.is_authenticated:
        user = request.user
    form = TakhminForm(request.POST)
    if request.method == 'POST':
        if form.is_valid():
            mabda = form.cleaned_data['mabda']
            maghsad = form.cleaned_data['maghsad']
            mashine = form.cleaned_data['mashine']
            k_metr = form.cleaned_data['k_metr']
            bar = Takhmin.objects.get(mabda=mabda,maghsad=maghsad)
            hazine = bar.hazine
            hazine_mashine = 1
            if mashine.name == "تک":
                hazine_mashine = 1.3
            if mashine.name == "جفت":
                hazine_mashine = 1.8
            if mashine.name == "تریلی":
                hazine_mashine = 2.2

            hazine_metr = 0
            if k_metr <0:
                hazine_metr =0
            elif k_metr < 10:
                hazine_metr = 70000* k_metr
            elif k_metr < 20:
                hazine_metr = 60000* k_metr
            else:
                hazine_metr = 50000* k_metr
            hazine_kol = hazine* hazine_mashine + hazine_metr
            hazine_kol = int(hazine_kol)
            hazine_kol= str(hazine_kol)
            print(hazine_kol)
            hazine_kol2 = ','.join(reversed([hazine_kol[max(0,i-3):i]for i in range(len(hazine_kol),0,-3)]))
            # index = ','
            # for i in range(len(hazine_kol)):
            #     hazine_kol[i]= ','

            return render(request, 'takhmin_app/takhmin.html', {'form': form, 'hazine_kol': hazine_kol2, 'user': user})

    return render(request, 'takhmin_app/takhmin.html', {'form': form, 'user': user})

