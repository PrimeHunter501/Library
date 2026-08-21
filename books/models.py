from django.db import models

class Book(models.Model):
    #Campos básicos del libro
    title = models.CharField(max_length=200)  #Título del libro
    author = models.CharField(max_length=100) #Autor
    published_date = models.DateField()         #Fecha de publicación
    description = models.TextField()          #Descripción
    created_at = models.DateTimeField(auto_now_add=True)  # Fecha de creación automática

    def __str__(self):
        return self.title
