from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.views import View
from .forms import RegistrationForm

# Create your views here.

class RegisterView(View):
    def get(self, request):
        form = RegistrationForm()
        return render(request, "registration/register.html", {"form": form})
    
    def post(self, request):
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()#save information to database
            login(request, user)#login the user
            return redirect("home")#and return user to home
        return render(request, "registration/register.html", {"form": form})
    

