from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import UserProfile,ContactMessage,CropPrediction

class UserLoginForm(forms.Form):
    username = forms.CharField(max_length=150)
    password = forms.CharField(widget=forms.PasswordInput)

class UserSignupForm(UserCreationForm):
    email = forms.EmailField()

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'message']

class MessageForm(forms.Form):
    message = forms.CharField(label='Message', widget=forms.Textarea)

class UserProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['name', 'email', 'password', 'phone_number', 'has_smartphone', 'area', 'district', 'state']

class CropPredictionForm(forms.Form):
    n_soil = forms.FloatField(label='N Soil')
    p_soil = forms.FloatField(label='P Soil')
    k_soil = forms.FloatField(label='K Soil')
    temperature = forms.FloatField(label='Temperature')
    humidity = forms.FloatField(label='Humidity')
    ph = forms.FloatField(label='pH')
    rainfall = forms.FloatField(label='Rainfall')
    state = forms.CharField(label='State')


class UploadImageForm(forms.Form):
    image = forms.ImageField()

class SoilMoistureForm(forms.Form):
    month = forms.IntegerField(label='Month')
    day = forms.IntegerField(label='Day')
    avg_pm1 = forms.FloatField(label='Average PM1')
    avg_pm2 = forms.FloatField(label='Average PM2')
    avg_pm3 = forms.FloatField(label='Average PM3')
    avg_am = forms.FloatField(label='Average AM')
    avg_lum = forms.FloatField(label='Average Luminance')
    avg_temp = forms.FloatField(label='Average Temperature')
    avg_humd = forms.FloatField(label='Average Humidity')
    avg_pres = forms.FloatField(label='Average Pressure')