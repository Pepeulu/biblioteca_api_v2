from django.shortcuts import render
from django import views
from rest_framework import viewsets
from rest_framework.permissions import AllowAny
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser
from .models import Livros
from .serializer import LivroSerializer
from pdf2image import convert_from_bytes
from django.core.files.base import ContentFile
from io import BytesIO
from rest_framework.response import Response


# Create your views here.

class LivroView(viewsets.ModelViewSet):
    queryset = Livros.objects.all()
    serializer_class = LivroSerializer
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def get_permissions(self):
        return[AllowAny()]
    
    