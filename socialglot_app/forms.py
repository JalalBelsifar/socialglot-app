from django import forms

class RegistrationForm(forms.Form):
    email = forms.EmailField(label='Your email')

class EditProfileForm(forms.Form):
    username = forms.CharField(max_length=150)
    bio = forms.CharField(widget=forms.Textarea)
    email = forms.EmailField()
    avatar = forms.ImageField()