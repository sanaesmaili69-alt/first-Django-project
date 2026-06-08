from django.db import models

# Create your models here.

class posts(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField(max_length=250)
    message = models.TextField()
    subject = models.CharField(max_length=100)
    status = models.BooleanField(default=False)
    discription = models.TextField(blank=True)
    # image = models.ImageField(upload_to='posts/images/',blank=True , null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    created_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.name}-{self.created_at}"