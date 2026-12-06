from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import JobApplication
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from .serializers import ApplicationSerializer

def home(request):
    return render(request,'application/index.html')

@api_view(['GET','POST'])
@permission_classes([IsAuthenticated])
def applications_list(request):
    if request.method == 'POST':
        serializer = ApplicationSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save(user = request.user)
            return redirect('home')
        
        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )
    else:
        curruser = request.user
        apps = JobApplication.objects.filter(user = curruser)
        serializer = ApplicationSerializer(apps,many=True)
        return Response(serializer.data)

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def remove_application(request,pk):
    curruser = request.user
    apps = get_object_or_404(JobApplication,pk = pk,user = curruser)
    apps.delete()
    return Response({
        'message': 'Application removed successfully'
    },
    status = status.HTTP_204_NO_CONTENT)

@api_view(['GET','PATCH'])
@permission_classes([IsAuthenticated])
def edit_application(request,pk):
    app = get_object_or_404(
        JobApplication,
        pk = pk,
        user = request.user
    )
    if request.method == 'GET':
        serializer = ApplicationSerializer(app)
        return Response(serializer.data)
    serializer = ApplicationSerializer(app, data = request.data, partial = True)
    if serializer.is_valid():
        serializer.save()
        return redirect('home')
        # return Response(serializer.data)
    return Response(
        serializer.errors,
        status = status.HTTP_404_BAD_REQUEST
    )