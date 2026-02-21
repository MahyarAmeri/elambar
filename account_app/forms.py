from django import forms
from .models import Ostan, Jens, Mashine
from django.core.validators import ValidationError

ostan = Ostan.objects.all()
jens = Jens.objects.all()
mashine = Mashine.objects.all()
cars = [('خاور', 'خاور'), ('تک', 'تک'), ('جفت', 'جفت'), ('تریلی', 'تریلی')]
class register_ranandeForm(forms.Form):
    phone =forms.CharField(max_length=11, widget=forms.TextInput(attrs={'class':'input1','placeholder':'شماره تماس'}),)
    meli_code = forms.CharField(max_length=10, widget=forms.TextInput(attrs={'class':'input1', 'placeholder': 'کد ملی'}))
    fname = forms.CharField(max_length=40, widget=forms.TextInput(attrs={'class':'input1', 'placeholder':'نام'}))
    lname = forms.CharField(max_length=50, widget=forms.TextInput(attrs={'class':'input1', 'placeholder': 'نام خانوادگی'}))
    mashine = forms.ChoiceField(widget=forms.RadioSelect, choices=cars)




class register_motesadiForm(forms.Form):
    phone = forms.CharField(max_length=11, widget=forms.TextInput(attrs={'class':'input1','placeholder':'شماره تماس'}),)
    meli_code = forms.CharField(max_length=10, widget=forms.TextInput(attrs={'class':'input1', 'placeholder':'کد ملی'}))
    fname = forms.CharField(max_length=40, widget=forms.TextInput(attrs={'class':'input1', 'placeholder':'نام'}))
    lname = forms.CharField(max_length=50, widget=forms.TextInput(attrs={'class':'input1', 'placeholder': 'نام خانوادگی'}))



class loginForm(forms.Form):
    username = forms.CharField(max_length=11, widget=forms.TextInput(attrs={'class':'input1','placeholder':'پیش فرض شماره تماس شماست'}))
    password = forms.CharField(max_length=10, widget=forms.TextInput(attrs={'class':'input1','placeholder':'پیش فرض کد ملی شماست'}))


class barForm(forms.Form):
    mabda =forms.ModelChoiceField(queryset=ostan, widget=forms.Select(attrs={'class':'input1'}))
    maghsad = forms.ModelChoiceField(queryset=ostan, widget=forms.Select(attrs={'class':'input1'}))
    jens = forms.ModelChoiceField(queryset=jens, widget=forms.Select(attrs={'class':'input1'}))
    vazn = forms.FloatField(min_value=0, max_value=30, widget=forms.TextInput(attrs={'class':'input1'}))
    mashines = forms.ModelMultipleChoiceField(queryset=mashine, widget=forms.CheckboxSelectMultiple())
    hazine = forms.IntegerField(min_value=100000,max_value=50000000, widget=forms.TextInput(attrs={'class':'input2','placeholder':'تومان'}))
    text = forms.CharField(widget=forms.Textarea(attrs={'class':'input3'}))


class filter_barForm(forms.Form):
    mabda = forms.ModelChoiceField(required=False ,queryset=ostan, widget=forms.Select(attrs={'class':'input1'}))
    maghsad = forms.ModelChoiceField(required=False ,queryset=ostan, widget=forms.Select(attrs={'class': 'input1'}))


class reportForm(forms.Form):
    description = forms.CharField(widget=forms.Textarea(attrs={'class':'input1'}))


class edit_passwordForm(forms.Form):
    password = forms.CharField(widget=forms.TextInput(attrs={'class':'input1'}))
    password2 = forms.CharField(widget=forms.TextInput(attrs={'class': 'input1'}))


class edit_ostan_form(forms.Form):
    ostan = forms.ModelChoiceField(queryset=ostan, widget=forms.Select(attrs={'class':'input1'}))