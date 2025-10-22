from django import forms

from hospitalapp.models import Cita


class CitaForm(forms.ModelForm):
    class Meta:
        model = Cita
        fields = '__all__'
        labels = {
            "ncliente" : "Nombre",
            "apellidos" : "Apellidos",
            "dni" : "DNI",
            "fecha" : "Fecha de la cita",
            "hora" : "Hora de la cita",
            "medicacion" : "Medicación",
            "medicamento" : "Medicamento",
            "dosis" : "Dosis"
        }
        widgets = {
            "fecha": forms.DateInput(attrs={"type":"date"}),
            "hora" : forms.TimeInput(attrs={"type":"time"}),
            "proximaCita": forms.DateInput(attrs={"type":"date"})
        }
        error_messages = {
            "ncliente": {
                "max_length" : "El nombre debe tener menos de 20 caracteres",
                "required": "El nombres es requerido"
                
            },
            "apellidos" : {
                "max_length" : "Los apellidos deben tener al menos 50 caracteres",
                "required" : "Los apellidos son requeridos"
            },
            "dni" : {
                "max_length" : "El Dni debe tener exactamente 9 caracateres",
                "min_length" : "El Dni debe tener exactamente 9 caracteres",
                "required" : "El Dni es requerido"
            },
            "medicacion" : {
                "required": "El campo medicación es requerido"
            }
        }