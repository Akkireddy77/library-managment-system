
from django.shortcuts import render
from django.urls import reverse_lazy
from django.contrib.auth.forms import UserCreationForm
from django.views import generic

class SignView(generic.CreateView):
    from_class =  UserCreationForm
    success_url = reverse_lazy
    template_name = 'signup.html'