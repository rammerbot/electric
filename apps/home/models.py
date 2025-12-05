from django.db import models

# Create your models here.
class Project(models.Model):
    TAG_OPTIONS = [
        ('electric', 'Electric'),
        ('solar', 'Solar'),
        ('cameras', 'Cameras'),
        ('emergency', 'Emergency'),
    ]

    title = models.CharField(max_length=200)
    tag = models.CharField(max_length=50, choices=TAG_OPTIONS)
    image = models.ImageField(upload_to='projects/')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
class Service(models.Model):
    name = models.CharField(max_length=100)
    details = models.TextField()
    icon = models.ImageField(upload_to='services/')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    
class ContactMessage(models.Model):
    name = models.CharField(verbose_name="Nombre",max_length=100)
    email = models.EmailField(verbose_name="Correo Electrónico", blank=True)
    phone = models.CharField(verbose_name="Telefono", max_length=20 )
    message = models.TextField()
    sent_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Message from {self.name} <{self.email}>'
    
class Review(models.Model):
    author = models.CharField(max_length=100)
    content = models.TextField()
    rating = models.IntegerField()
    image = models.ImageField(upload_to='reviews/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Review by {self.author} - Rating: {self.rating}'