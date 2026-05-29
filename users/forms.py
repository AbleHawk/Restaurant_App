#Тут допоміг ГПТ
from django import forms
from django.contrib.auth.models import User

from .models import Profile


class ProfileForm(forms.ModelForm):

    username = forms.CharField(max_length=150)

    email = forms.EmailField()

    class Meta:
        model = Profile

        fields = [
            'avatar',
            'phone',
            'address',
        ]

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)

        super().__init__(*args, **kwargs)

        if user:
            self.fields['username'].initial = user.username
            self.fields['email'].initial = user.email

    def save(self, commit=True):
        profile = super().save(commit=False)

        # UPDATE USER DATA
        profile.user.username = self.cleaned_data['username']
        profile.user.email = self.cleaned_data['email']

        profile.user.save()

        if commit:
            profile.save()

        return profile