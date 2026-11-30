from django.shortcuts import render,redirect
from django.contrib.auth.models import User, auth
from django.http import HttpResponse

def register(request):
    if request.method == 'POST':
        first_name = request.POST['firstname']
        last_name = request.POST['lastname']
        nick_name = request.POST['nickname']
        email = request.POST['email']
        password1 = request.POST['Pwd1']
        password2 = request.POST['Pwd2']
        if password1 != password2:
            print("Passwords do not match , check once")
            return HttpResponse('Passwords do not match !')
        else:
            if User.objects.filter(username=nick_name).exists():
                print("Username taken")
                return HttpResponse('Username taken !')
            if User.objects.filter(email = email).exists():
                print("email taken")
                return HttpResponse('email taken !')
            else:
                user = User.objects.create_user(username = nick_name, password=password1, first_name = first_name,last_name = last_name,email=email)
                user.save()
                print(f"{repr(nick_name)}'s details saved successfully")
            return redirect('/')
    return render(request,'register.html')
    