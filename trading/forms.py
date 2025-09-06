# forms.py
from django import forms
from django.contrib.auth.models import User
from .models import Profile

CITY_CHOICES = [
    ('', 'Select a City'),
    ('City 1', 'City 1'),
    ('City 2', 'City 2'),
    ('City 3', 'City 3'),
]

class PartnerForm(forms.Form):
    name = forms.CharField(
        label='Your Name',
        max_length=100,
        widget=forms.TextInput(attrs={
            'placeholder': 'Your Name',
            'class': 'rounded-xl bg-white px-5 py-3 text-black text-lg placeholder:text-black placeholder:font-normal'
        })
    )
    phone = forms.CharField(
        label='Phone Number',
        max_length=15,
        widget=forms.TextInput(attrs={
            'placeholder': 'Phone Number',
            'class': 'rounded-xl px-5 bg-white py-3 text-black text-lg placeholder:text-black placeholder:font-normal'
        })
    )
    email = forms.EmailField(
        label='Email',
        widget=forms.EmailInput(attrs={
            'placeholder': 'E-Mail Id',
            'class': 'w-full rounded-xl bg-white px-5 py-3 text-black text-lg placeholder:text-black placeholder:font-normal'
        })
    )
    city = forms.ChoiceField(
        choices=CITY_CHOICES,
        widget=forms.Select(attrs={
            'class': 'rounded-xl px-5 py-3 text-black text-lg appearance-none bg-white relative'
        })
    )
    pincode = forms.CharField(
        label='Pin Code',
        max_length=10,
        widget=forms.TextInput(attrs={
            'placeholder': 'Pin Code',
            'class': 'rounded-xl px-5 py-3 bg-white text-black text-lg placeholder:text-black placeholder:font-normal'
        })
    )



class RegisterForm(forms.Form):
    email = forms.EmailField(label='E-mail Id')
    full_name = forms.CharField(max_length=255)
    mobile_number = forms.CharField(max_length=15, required=False)
    password = forms.CharField(widget=forms.PasswordInput)
    password2 = forms.CharField(widget=forms.PasswordInput, label='Confirm Password')

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError('This email is already registered.')
        return email

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        password2 = cleaned_data.get('password2')
        if password and password2 and password != password2:
            raise forms.ValidationError('Passwords do not match.')
        return cleaned_data

    def save(self):
        email = self.cleaned_data['email']
        password = self.cleaned_data['password']
        full_name = self.cleaned_data['full_name']
        mobile_number = self.cleaned_data['mobile_number']

        user = User.objects.create_user(
            username=email,
            email=email,
            password=password,
        )
        Profile.objects.create(
            user=user,
            full_name=full_name,
            mobile_number=mobile_number
        )
        return user

class LoginForm(forms.Form):
    email = forms.EmailField(
        label='E-mail Id',
        max_length=255,
        widget=forms.EmailInput(attrs={'placeholder': 'Enter your email'})
    )
    password = forms.CharField(
        label='Password',
        widget=forms.PasswordInput(attrs={'placeholder': 'Enter your password'})
    )