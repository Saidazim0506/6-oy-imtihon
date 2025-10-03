from django.db import models

# Create your models here.

class Book(models.Model):
    name = models.CharField(max_length=100, verbose_name="Kitob nomi")
    author = models.CharField(max_length=100, verbose_name="Muallifi")
    published = models.DateTimeField(auto_now_add=True, verbose_name="Chiqarilgan sanasi")

    def __str__(self):
        return self.name