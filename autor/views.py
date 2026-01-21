from django.shortcuts import render
from django import views
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.permissions import AllowAny
from rest_framework.parsers import FormParser, MultiPartParser, JSONParser
from .models import Autor
from .serializer import AutorSerializer
from livros.models import Livros
from rest_framework.response import Response
from livros.serializer import LivroSerializer
# Create your views here.

class AutorView(viewsets.ModelViewSet):
    queryset = Autor.objects.all()
    serializer_class = AutorSerializer
    parser_classes = [MultiPartParser, FormParser, JSONParser]
    
    def get_permissions(self):
        return [AllowAny()]
    
    @action(detail=True, methods=["get"], url_path="livros_autor")
    def livros_autor(self, request, pk=None):
        autor = self.get_object()
        livros = autor.autor_livros.all()
        serializer = LivroSerializer(livros, many=True, context = self.get_serializer_context())
        return Response(serializer.data)
    
    