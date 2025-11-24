from django.shortcuts import redirect, render

from .forms import Registerform
from .models import Contact
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login,logout
from django.contrib.auth.decorators import login_required
# Create your views here.
def index(request):
    return render(request, 'index.html')
def contact(request):
    if  request.method=='POST':
        name=request.POST.get('name')
        email=request.POST.get('email')
        subject=request.POST.get('subject')
        message=request.POST.get('message')
        
        Contact.objects.create(name=name, email=email, subject=subject, message=message)
        return render(request, 'contact.html')
    
    return render(request, 'contact.html')
def about(request):
    return render(request, 'about.html')
def register_user(request):
    if request.method=='POST':
        form=Registerform(request.POST) # get data from user
        if form.is_valid():
            form.save() #save user to database
            return redirect('login')
    else:
        form=Registerform()

    return render(request, 'register.html',{'form':form})
def login_user(request):
    if request.method=="POST":
        form=AuthenticationForm(data=request.POST)
        if form.is_valid():
            user=form.get_user()
            login(request,user)
            return redirect('profile')
    else:
        form=AuthenticationForm()
    return render(request, 'login.html',{'form':form})
@login_required
def profile(request):
    return render(request, 'profile.html')

def logout_user(request):
    logout(request)
    return redirect('index')