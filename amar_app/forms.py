from django import forms
from account_app.models import Ostan, Mashine, Jens
ostan = Ostan.objects.all()
mashine = Mashine.objects.all()
jens = Jens.objects.all()
karbaran = [('همه','همه'),('متصدی','متصدی'),('راننده','راننده')]
active = [('همه','همه'),('فعال','فعال'), ('غیر فعال','غیر فعال')]

class amar_bar_form(forms.Form):
    mabda = forms.ModelChoiceField(required=False ,queryset=ostan, widget=forms.Select(attrs={'class': 'input1'}))
    maghsad = forms.ModelChoiceField(required=False ,queryset=ostan, widget=forms.Select(attrs={'class': 'input1'}))
    min_hazine = forms.IntegerField(min_value=0 ,required=False ,widget=forms.NumberInput(attrs={'class': 'input1'}))
    max_hazine = forms.IntegerField(max_value=100000000, required=False ,widget=forms.NumberInput(attrs={'class': 'input1'}))
    mashines = forms.ModelChoiceField(required=False,queryset=mashine , widget=forms.Select(attrs={'class': 'input1'}))
    jens = forms.ModelChoiceField(required=False, queryset=jens, widget=forms.Select(attrs={'class': 'input1'}))
class amar_user_form(forms.Form):
    ostan = forms.ModelChoiceField(required=False, queryset=ostan, widget=forms.Select(attrs={'class': 'input1'}))
    karbar = forms.ChoiceField(required=False, choices=karbaran, widget=forms.Select(attrs={'class': 'input1'}))
    mashines = forms.ModelChoiceField(required=False,queryset=mashine , widget=forms.Select(attrs={'class': 'input1'}))
    active = forms.ChoiceField(required=False, choices=active, widget=forms.Select(attrs={'class': 'input1'}))
    meli_code = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'input1'}))
    phone = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'input1'}))