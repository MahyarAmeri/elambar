from takhmin_app import views
from django.urls import path


name = 'takhmin_app'
urlpatterns = [
    path('', views.takhmin, name='takhmin'),
]