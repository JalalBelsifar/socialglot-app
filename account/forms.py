from django import forms

class LoginForm(forms.Form):
    username = forms.CharField(max_length=50)
    password = forms.CharField(widget=forms.PasswordInput)


class SignupForm(forms.Form):
    username = forms.CharField(max_length=50)
    password = forms.CharField(widget=forms.PasswordInput)
    email = forms.EmailField()
    # firstname = forms.CharField(max_length=250)
    # lastname = forms.CharField(max_length=250)
    age = forms.IntegerField()
    website = forms.URLField()
    bio = forms.CharField(widget=forms.Textarea)