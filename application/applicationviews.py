from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import JobApplication

def home(request):
    return render(request,'application/index.html')

def applicationList(request):
    pass

def add_application(request):
    if request.method =='POST':
        app1 = JobApplication()
        app1.company = request.POST['company']
        app1.job_title = request.POST['title']
        app1.location = request.POST['location']
        app1.date = request.POST['date']
        app1.status = request.POST['status']
        app1.jobDescription = request.FILES['jobdescription']
        app1.url = request.POST['url']
        app1.notes = request.POST['notes']
        app1.save()
        return redirect('/')
    else:
        return render(request,'application/index.html') 
