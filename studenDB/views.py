from django.shortcuts import render,redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import authenticate,login,logout

from django.contrib import messages
# Create your views here.

def home(request):
    if request.method=="POST":
        username = request.Post.get("username")
        password = request.Post.get("password")
        user = authenticate(username==username,password==password)
        if user is not None:
            messages.success("Login Successfully")
            redirect(request,"home")

        else:
            messages.error("Failure to Login")
            redirect(request,"home")

    return render(request,'home.html',{})

def about(request):
    return render(request, 'about.html',{})

def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,"registration successfully")
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request,'register.html',{'form':form})

def logout(request):
    logout(request)
    messages.success(request,"logout successfuly")
    return redirect("home")