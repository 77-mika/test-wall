from django.shortcuts import render
from rest_framework.views import APIView
from accounts.serializers import UserSerializer
from rest_framework.response import Response
from rest_framework.status import *




class UserView(APIView):

    serializer_class = UserSerializer
    def get(self, request):
        user = request.user
        serializer =  UserSerializer(user)
        return Response(serializer.data, status=HTTP_200_OK)
    
    def put(self, request):
        user = request.user
        serializer = UserSerializer(instance=user,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=HTTP_200_OK)
        
        return Response(serializer.errors, status=HTTP_400_BAD_REQUEST)
    

