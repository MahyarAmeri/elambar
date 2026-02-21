from django.urls import path
from . import views

app_name = 'massage_app'
urlpatterns = [
    path('', views.massage, name='massage'),
    path('answer/', views.answer, name='answer'),
]