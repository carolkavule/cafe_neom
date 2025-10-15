from django import forms 
from .models import Booking, ContactMessage, Review
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User



class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ["name", "email", "date", "time", "guests"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Your Name"}),
            "email": forms.EmailInput(attrs={"placeholder": "Your Email"}),
            "date": forms.DateInput(attrs={"type":"date"}),
            "time": forms.TimeInput(attrs={"type":"time"}),
            "guests": forms.NumberInput(attrs={"placeholder": "Number of Guests"}),


        }



class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ["name", "email", "message"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Your Name"}),
            "email": forms.EmailInput(attrs={"placeholder": "Your Email"}),
            "message": forms.Textarea(attrs={"placeholder": "Your Message"}),
        }


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['customer_name', 'email', 'rating', 'comment']
        widgets = {
            'customer_name': forms.TextInput(attrs={'placeholder': 'Your name'}),
            'email': forms.EmailInput(attrs={'placeholder': 'Your email'}),
            'rating': forms.Select(),
            'comment': forms.Textarea(attrs={'placeholder': 'Your review'}),
        }

class SignupForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')


