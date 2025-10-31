from django import forms

class user_form(forms.Form):
    user_file = forms.FileField()
    user_prompt = forms.CharField()