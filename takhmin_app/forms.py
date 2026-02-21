from django import forms
from account_app.models import Ostan, Mashine

ostan = Ostan.objects.all()
mashine = Mashine.objects.all()



class TakhminForm(forms.Form):
    mabda = forms.ModelChoiceField(queryset=ostan, widget=forms.Select(attrs={'class': 'input1'}))
    maghsad = forms.ModelChoiceField(queryset=ostan, widget=forms.Select(attrs={'class': 'input1'}))
    mashine = forms.ModelChoiceField(queryset=mashine, widget=forms.Select(attrs={'class': 'input1'}))
    k_metr = forms.IntegerField(max_value=200 ,widget=forms.NumberInput(attrs={'class': 'input1'}))

