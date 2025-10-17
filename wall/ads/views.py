from django.shortcuts import render
from rest_framework.views import APIView
from .models import Ad
from .serializer import AdSerializer,AdDetailSerializer
from rest_framework.response import Response
from rest_framework.status import *
from .pagination import StandardResultPagination
from rest_framework.parsers import MultiPartParser
from .permissions import IsPublisherOrReadOnly
from rest_framework.permissions import IsAuthenticated
from django.db.models import Q
from drf_spectacular.utils import extend_schema, OpenApiParameter


class AdListView(APIView,StandardResultPagination):
    serializer_class = AdSerializer
    def get(self,request):
        queryset = Ad.objects.all()
        result = self.paginate_queryset(queryset, request)
        serializer =  AdSerializer(result, many=True, context={"request": request})

        return self.get_paginated_response(serializer.data)
    

class AdCreateView(APIView):
    serializer_class = AdSerializer
    parser_classes = (MultiPartParser,)
    permission_classes = [IsAuthenticated]
    def post(self,request):
        serializer = AdSerializer(data=request.data,context={"request": request})
        if serializer.is_valid():
            serializer.validated_data['publisher'] = request.user
            serializer.save()
            return Response(serializer.data, status=HTTP_201_CREATED)
        return Response(serializer.errors, status=HTTP_400_BAD_REQUEST)
    

class AdDetailView(APIView):
    serializer_class = AdSerializer
    parser_classes =  (MultiPartParser,)
    def get(self, reqeust, pk):
        instance = Ad.objects.get(id=pk)
        serializer = AdSerializer(instance, context={"request":reqeust})
        return Response(serializer.data, status=HTTP_200_OK)
    

    def patch(self, request, pk):
        instance = Ad.objects.get(id=pk)
        self.check_object_permissions(request, instance)
        serializer = AdDetailSerializer( instance=instance,data=request.data, context={"request":request}, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=HTTP_200_OK)
        
        return Response(serializer.errors, status=HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        instance = Ad.objects.get(id=pk)
        instance.delete()
        return Response({"status": "deleted"}, status=HTTP_200_OK)





@extend_schema(
    parameters=[
        OpenApiParameter(
            name="q",
            description="Search ads by title or caption",
            required=True,
            type=str,
        )
    ],
    responses=AdSerializer(many=True)
)
class AdSearchView(APIView, StandardResultPagination):
    serializer_class = AdSerializer
    parser_classes = (MultiPartParser,)

    def get(self, request):
        q = request.GET.get('q')
        queryset = Ad.objects.filter(Q(title__icontains=q) | Q(caption__icontains=q))

        page = self.paginate_queryset(queryset, request, view=self)
        if page is not None:
            serializer = self.serializer_class(page, many=True, context={"request": request})
            return self.get_paginated_response(serializer.data)

        serializer = self.serializer_class(queryset, many=True)
        return Response(serializer.data, status=HTTP_200_OK)