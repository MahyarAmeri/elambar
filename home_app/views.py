from django.shortcuts import render

def home(request):
    user = False
    if request.user.is_authenticated:
        user = request.user
    return render(request, 'home_app/home.html', {'user': user})
