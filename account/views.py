from django.shortcuts import render,redirect
from django.views import View
from django.contrib.auth.models import User
from account.forms import UserRegForm,LoginForm
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
# from django.contrib.auth.forms import UserCreationForm

# Create your views here.
class IndexView(View):
    def get(self,request,**kwargs):
        return render(request,"index.html")
    
class UserRegView(View):
    def get(self,request):
        form=UserRegForm()
        # form=UserCreationForm()
        return render(request,"reg.html",{"form":form})
    def post(self,request):
        form_data=UserRegForm(data=request.POST)
        # form_data=UserCreationForm(data=request.POST)
        if form_data.is_valid():
            form_data.save()
            return redirect('home')
        return render(request,'reg.html',{"form":form_data})
    
class LoginView(View):
    def get(self,request):
        form=LoginForm()
        return render(request,"login.html",{"form":form})
    def post(self,request):
        form_data=LoginForm(data=request.POST)
        if form_data.is_valid():
            uname=form_data.cleaned_data.get('username')
            pswd=form_data.cleaned_data.get('password')
            print(uname,pswd)
            user=authenticate(request,username=uname,password=pswd)
            if user:
                login(request,user)
                messages.success(request,"Login Successfull!")
                return redirect('uhome')
            else:
                messages.warning(request,"Invalid Username or Password.")
                return redirect('log')
        messages.error(request,"Invalid Inputs recieved!")
        return render(request,"login.html",{"form":form_data})
    

class Logout(View):
    def get(self,request):
        logout(request)
        messages.warning(request,"User Logged Out.")
        return redirect('log')
    
    