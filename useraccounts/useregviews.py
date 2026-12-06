from django.shortcuts import render,redirect
from django.contrib.auth.models import User, auth
from django.http import HttpResponse
from django.contrib import messages

def register(request):
    if request.method == 'POST':
        first_name = request.POST['firstname']
        last_name = request.POST['lastname']
        nick_name = request.POST['nickname']
        email = request.POST['email']
        password1 = request.POST['Pwd1']
        password2 = request.POST['Pwd2']
        if password1 != password2:
            print("Passwords do not match")
            messages.info(request,'Passwords do not match:(')
            return redirect('register')
        else:
            if User.objects.filter(username=nick_name).exists():
                print("Username taken")
                messages.info(request,'Username already exists')
                return redirect('register')
            if User.objects.filter(email = email).exists():
                print("email taken")
                messages.info(request,'email is alread registered, please sign in!')
                return redirect('login')
            else:
                user = User.objects.create_user(username = nick_name, password=password1, first_name = first_name,last_name = last_name,email=email)
                user.save()
                print(f"{repr(nick_name)}'s details saved successfully")
                return redirect('login')

    return render(request,'register.html')

def login(request):
    if request.method =='GET':
        return render(request,'login.html')
    else:
        username = request.POST['username']
        password = request.POST['password']

        user = auth.authenticate(username = username, password = password)
        if user is not None:
            auth.login(request,user)
            return redirect('home')
        else:
            messages.INFO('Invalid credentials')
            return redirect('login')

def logout(request):
    auth.logout(request)
    return redirect('login')
    