from django.shortcuts import render,redirect
from django.contrib.auth.models import User,auth
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required

# Create your views here.
def home(request):
    return render(request,'home.html')
def loginpage(request):
    return render(request,'loginpage.html')
def register(request):
    return render(request,'register.html')

@login_required(login_url='loginpage')
def about(request):
    # if 'uid' in request.session:
    #     return render(request,'about.html')
    # if request.user.is_authenticated:
    #     return render(request,'about.html')
    # else:
        # return render(request,'loginpage.html')
    return render(request,'about.html')
def createuser(request):
    if request.method=='POST':
        first_name=request.POST['fname']
        last_name=request.POST['lname']
        username=request.POST['username']
        password=request.POST['password']
        cpassword=request.POST['cpassword']
        email=request.POST['email']

        if password==cpassword:
            if User.objects.filter(username=username).exists():
                messages.info(request,'This username already exists..')
                return redirect('register')
            else:
                user=User.objects.create_user(
                    first_name=first_name,
                    last_name=last_name,
                    username=username,
                    password=password,
                    email=email)
                user.save()
        else:
            messages.info(request,'Password doesnot match ')    
            return redirect('register')  
        return redirect('loginpage')  
    
def loginfn(request):
    if request.method=='POST':
        username=request.POST['username']
        password=request.POST['password']
        user=auth.authenticate(username=username,password=password)
        if user is not None:
            if user.is_staff ==1:
                login(request,user)
                return redirect('adminpage')
            else:
                auth.login(request,user)
                messages.info(request,f'Welcome {username}')
                return redirect('about')

            #request.session['uid']=user.id
            
        else:
            messages.info(request,'Invalide username or password ')
            return redirect('loginpage')
    return render(request,'loginfn.html')    
def logoutfn(request):
    if request.user.is_authenticated:
        # request.session['uid']= ""
        auth.logout(request)
        return redirect('home')
def logoutadmin(request):
    if request.user.is_authenticated:
        # request.session['uid']= ""
        auth.logout(request)
        return redirect('home')    

def adminpage(request):
    return render(request,'adminpage.html')