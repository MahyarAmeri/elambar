from django.urls import path
from . import views

app_name = 'account_app'
urlpatterns = [
    path('accounts/registerranande' ,views.register_ranande, name='register_ranande' ),
    path('accounts/registermotesadi', views.register_motesadi, name='register_motesadi' ),
    path('accounts/loginranande' ,views.login_ranande, name='login_ranande' ),
    path('accounts/loginmotesadi' ,views.login_motesadi, name='login_motesadi' ),
    path('accounts/logout' ,views.logout_user, name='logout_user' ),
    path('accounts/motesadi', views.page_motesadi, name='page_motesadi' ),
    path('accounts/ranande', views.page_ranande, name='page_ranande' ),
    path('accounts/elambar', views.elam_bar, name='elam_bar' ),
    path('accounts/delete/<int:pk>', views.delete_user, name='delete_user' ),
    path('accounts/report/<int:pk>', views.report, name='report' ),
    path('reportchek/', views.report_chek, name='report_chek' ),
    path('accounts/motesadi/pishnahadi/<int:pk>', views.pishnahadi, name='pishnahadi' ),
    path('accounts/editpassword/', views.edit_password, name='edit_password' ),
    path('accounts/deleteaccount/', views.delete_account, name='delete_account' ),
    path('accounts/ranande/edit_ostan/', views.edit_ostan, name='edit_ostan' ),
    path('accounts/bar/delete/<int:pk>', views.bar_delete, name='bar_delete' ),
]