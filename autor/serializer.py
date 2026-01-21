from rest_framework import serializers
from .models import Autor
from livros.serializer import LivroSerializer
# from autor.models import 
class AutorSerializer(serializers.ModelSerializer):
    livros = LivroSerializer(many=True, read_only=True)
    class Meta:
        model = Autor
        fields = [
            'id_autor',
            'nome',
            'pseudonimo',
            'data_de_nascimento',
            'livros'
        ]