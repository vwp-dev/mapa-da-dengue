from django.db import models

class dengueSpots(models.Model):
    TYPES = [
        ('1', 'Foco de Mosquito'),
        ('2', 'Caso Suspeito'),
        ('3', 'Caso Confirmado'),
    ]
    title = models.CharField(max_length=100)
    type_location = models.CharField(max_length=3, choices=TYPES, default='1')
    latitude = models.FloatField()
    longitude = models.FloatField()
    description = models.TextField(blank=True)
    registration_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.type_location} - {self.title}"