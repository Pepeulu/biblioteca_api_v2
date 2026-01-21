from django.db import models

# Create your models here.

class Autor(models.Model):
    id_autor = models.AutoField(primary_key=True)
    nome = models.TextField(null=False)
    pseudonimo = models.TextField(null=False)
    data_de_nascimento = models.DateField(null=False)

    
