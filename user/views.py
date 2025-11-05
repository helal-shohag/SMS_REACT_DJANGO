from django.shortcuts import render
from django.http import JsonResponse
from rest_framework.decorators import api_view,permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from drf_yasg.utils import swagger_auto_schema as swagger
from .models import User
from .serializers import UserSerializers

# Create your views here.

@api_view(['GET','POST'])
def Profile(request):
    if request.method == 'GET':
        if not request.user.is_authenticated:
            return Response({'messege' : 'user not authenticated'},status = 401)
        
        if request.user.role == 'admin':
            user = User.objects.all()
        else:
            user = User.objects.filter(id = request.user.id)  

        serializer = UserSerializers(user,many =True)

        return Response(serializer.data)          

    elif request.method == 'POST':
        serializer = UserSerializers(data= request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status =201)
        return Response(serializer.errors,status = 400) 
           