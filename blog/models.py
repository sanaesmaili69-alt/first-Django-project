from django.db import models

# Create your models here.

class comments(models.Model):
    name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=150)
    email = models.EmailField(max_length=250)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['name']
        verbose_name = 'name'
        verbose_name_plural = 'کامنت ها'
    
def __str__(self):
        return f"{self.email}"