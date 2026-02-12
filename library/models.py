from django.db import models

# Create your models here.
class book(models.Model):
    title= models.CharField(max_length=100)
    author= models.CharField(max_length=150)
    publication_year= models.IntegerField()
    isbn= models.CharField(max_length=13, blank=True)

