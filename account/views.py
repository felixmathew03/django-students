from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from .forms import SigninForm
# Create your views here.
def signup(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        cpassword = request.POST['cpassword']
        email = request.POST['email']
        if password == cpassword :
            user = User.objects.create_user(
                        username=username,
                        password=password,
                        email=email
                    )
            user.save()
        else:
            return render(request, 'account/signup.html',{'error':'Passwords does not match'})
    return render(request, 'account/signup.html')

def signin(request):
    if request.method == 'POST':
        form = SigninForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request,username=username,password=password)
            if user:
                login(request,user)
                return redirect('students')
            else:
                return render(request,'account/signin.html',{'error':'Invalid credentials'})
    else:
        form = SigninForm()      
    return render(request,'account/signin.html',{'form':form})

def signout(request):
    logout(request)
    return redirect('home')
    