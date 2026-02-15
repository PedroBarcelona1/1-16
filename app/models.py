from django.db import models
from django.contrib.auth.models import User

CASAS = [
    ('H01', 'Casa'),
    ('A01', 'Apartamento'),
    ('D01', 'Dúplex'),
]

class Person(models.Model):
    name = models.CharField(max_length=50)
    birth = models.DateField()
    slug = models.SlugField()
    propic = models.ImageField(upload_to='archivos', default='images/foto2.jpg')
    
    def __str__(self):
        return self.name
    
class NumeroTelefono(models.Model):
    person = models.ForeignKey(Person, on_delete=models.CASCADE) 
    number = models.CharField(max_length=20)  
    type = models.CharField(max_length=20, choices=[('home', 'Home'), ('work', 'Work'), ('mobile', 'Mobile')], default='mobile')

    def __str__(self):
        return f"{self.number} ({self.type}) - {self.person.name}"
    
class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.FloatField()
    description = models.TextField()
    category = models.CharField(max_length=3, choices=CASAS)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    date_published = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name}, by {self.user}"


