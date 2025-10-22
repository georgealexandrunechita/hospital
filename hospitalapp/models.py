from django.db import models
from django.core.validators import MinLengthValidator
from django.forms import ValidationError

def valida1(value):
    if value < 1 :
        raise ValidationError('El número debe ser al menos 1')

def multiple3(value):
    if value % 3 != 0:
        raise ValidationError('El número debe ser múltiplo de 3')
# Create your models here.
class Cita (models.Model):
    ncliente = models.CharField(max_length=20)
    apellidos = models.CharField(max_length=50)
    dni = models.CharField(max_length=9, validators= [MinLengthValidator(9)])
    fecha = models.DateField()
    hora = models.TimeField()
    proximaCita = models.DateField()
    medicacion = models.BooleanField()
    medicamento = models.CharField(blank=True)
    dosis = models.IntegerField(blank = True, null= True, validators=[valida1, multiple3] )
    
    def clean(self):
        super().clean()
        if(self.proximaCita < self.fecha):
            raise ValidationError({"La próxima fecha debe ser posterior"})
        