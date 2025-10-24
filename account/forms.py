from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password
from django.contrib.auth import authenticate
from .models import Profile  # ✅ Add this import

class SignUpForm(forms.Form):
    first_name = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={
            'id': 'FirstName',
            'name': 'FirstName',
            'required': True,
            'placeholder': "John"
        })
    )
    last_name = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={
            'id': 'LastName',
            'name': 'LastName',
            'required': True,
            'placeholder': "Doe"
        })
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'id': "email",
            'name': "email",
            'required': True,
            'placeholder': 'john.doe@example.com'
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'id': "Password",
            'name': "Password",
            'required': True,
            'placeholder': 'Create a strong password'
        })
    )
    confirm_password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'id': "ConfirmPassword",
            'name': "ConfirmPassword",
            'required': True,
            'placeholder': 'Repeat your password'
        })
    )

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        if password and confirm_password and password != confirm_password:
            raise forms.ValidationError("Passwords do not match.")
        return cleaned_data

    def save(self):
        data = self.cleaned_data
        user = User.objects.create(
            username=data['email'],  # using email as username
            first_name=data['first_name'],
            last_name=data['last_name'],
            email=data['email'],
            password=make_password(data['password'])  # hash password
        )

        # Optional: Create a profile
        Profile.objects.create(user=user)

        return user


class LoginForm(forms.Form):
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'id': "email",
            'name': "email",
            'required': True,
            'placeholder': 'Enter your email'
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'id': "password",
            'name': "password",
            'required': True,
            'placeholder': 'Enter your password'
        })
    )

    def clean(self):
        cleaned_data = super().clean()
        email = cleaned_data.get("email")
        password = cleaned_data.get("password")

        if email and password:
            user = authenticate(username=email, password=password)
            if not user:
                raise forms.ValidationError("Invalid email or password.")
            self.user = user  # store authenticated user
        return cleaned_data

    def get_user(self):
        return getattr(self, 'user', None)
