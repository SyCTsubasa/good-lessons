# models.py
from django.db import models
from django.contrib.auth.models import User

class Perfil(models.Model):
    TIPO_CHOICES = [
        ('alumno', 'Alumno'),
        ('profesor', 'Profesor'),
        ('ambos', 'Ambos'),
    ]
    
    usuario = models.OneToOneField(User, on_delete=models.CASCADE)
    tipo = models.CharField(max_length=10, choices=TIPO_CHOICES)
    nombre_completo = models.CharField(max_length=200)
    carrera = models.CharField(max_length=150)
    año_entrada = models.IntegerField(help_text="Año de entrada a la universidad")
    foto = models.ImageField(upload_to='perfiles/', null=True, blank=True)  # ← Agregar
    bio = models.TextField(blank=True)
    telefono = models.CharField(max_length=15, blank=True)
    
    def __str__(self):
        return f"{self.nombre_completo} - {self.tipo}"
# El modelo Clase queda igual
class Clase(models.Model):
    profesor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='clases_ofrecidas')
    materia = models.CharField(max_length=100)
    descripcion = models.TextField()
    precio_hora = models.DecimalField(max_digits=8, decimal_places=2)
    modalidad = models.CharField(max_length=20, choices=[
        ('presencial', 'Presencial'),
        ('online', 'Online'),
        ('ambas', 'Ambas')
    ])
    nivel = models.CharField(max_length=50)
    activa = models.BooleanField(default=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.materia} - {self.profesor.username}"
    
    def nombre_profesor(self):
        try:
            return self.profesor.perfil.nombre_completo
        except:
            return self.profesor.get_full_name() or self.profesor.username