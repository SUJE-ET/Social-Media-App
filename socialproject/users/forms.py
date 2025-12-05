from django import forms
from django.contrib.auth.models import User
from .models import Profile

class UserEditFrom(forms.ModelForm):
    class Meta:
        model = User
        fields = ("first_name",'last_name', 'email')

class ProfileEditFrom(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ("image",)
        widgets = {
            'image': forms.ClearableFileInput(attrs={
                'class': 'block text-gray-700 border rounded py-2 px-3 shadow bg-gray-100 cursor-pointer'
            })}

class LoginForm(forms.Form):
    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)

class UserRegistrationForm(forms.ModelForm):

    password = forms.CharField(label="Password", widget=forms.PasswordInput)
    password2 = forms.CharField(label="Confirm password", widget=forms.PasswordInput)


    class Meta:
        model = User
        fields = {"email", "username", "first_name"}

    def clean_password2(self):
        cd = self.cleaned_data
        p1 = cd.get('password')
        p2 = cd.get('password2')
        if p1 and p2 and p1 != p2:
            raise forms.ValidationError("Passwords do not match.")
        return p2
    
