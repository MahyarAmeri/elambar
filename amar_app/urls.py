from django.urls import path
from . import views

app_name = 'amar_app'

urlpatterns = [
    path('', views.amar_page, name='amar_page'),
    path('user/', views.amar_user, name='amar_user'),
    path('bar/', views.amar_bar, name='amar_bar'),
    path('user/<int:pk>', views.user_data, name='user_data'),
    # path('bar/<int:pk>', views.bar_data, name='bar_data'),
    path('user/active/<int:pk>', views.is_active, name='active_user'),
]