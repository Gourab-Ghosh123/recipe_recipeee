from django.db import models

# Create your models here.


class Recipe(models.Model):
    name =models.CharField(max_length= 200)  # Dish name
    ingredients = models.TextField()    #Ingrediants list
    instructions = models.TextField()   # Step by step instructions

    def __str__(self):
        return self.name    # Shows the dish name in admin panel