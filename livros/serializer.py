from rest_framework import serializers
from .models import Livros
class LivroSerializer(serializers.ModelSerializer):
    class Meta:
        model = Livros
        fields = [
            'id_livro',
            'nome_livro',
            'Ano_de_publicacao',
            'ISBN',
            'autor',
            'foto_livro',
            'livro_arquivo'
        ]
    