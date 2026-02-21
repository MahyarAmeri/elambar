from django import forms

class MassageForm(forms.Form):
    text = forms.CharField(max_length=300, widget=forms.TextInput(attrs={'class': 'input1', 'placeholder': 'پیام خود را بنویسید ...'}))


class AnswerForm(forms.Form):
    text = forms.CharField(max_length=300, widget=forms.TextInput(attrs={'class': 'input1', 'placeholder': 'جواب دهید ...'}))
