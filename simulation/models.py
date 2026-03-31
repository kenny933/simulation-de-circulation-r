from django.db import models

class Feu(models.Model):
    nom = models.CharField(max_length=50, unique=True)
    etat = models.CharField(
        max_length=10, 
        choices=[('rouge', 'Rouge'), ('vert', 'Vert'), ('orange', 'Orange')], 
        default='rouge'
    )

    def __str__(self):
        return f"{self.nom} - {self.etat}"

