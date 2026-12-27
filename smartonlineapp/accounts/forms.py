from django import forms
class RegisterForm(forms.Form):
    username = forms.CharField(max_length=20)
    password = forms.CharField(
        max_length=20,
        widget=forms.PasswordInput
    )
    email = forms.EmailField(widget=forms.PasswordInput)
    