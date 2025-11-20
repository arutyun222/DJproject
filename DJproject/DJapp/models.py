from django.db import models

class User(models.Model):
    username = models.CharField(max_length=50, unique=True)
    email = models.EmailField(unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.username

class UserPassport(models.Model):
    user = models.OneToOneField(
        User, 
        on_delete=models.CASCADE,
        primary_key=True 
    )
    passport_number = models.CharField(max_length=20)
    issued_by = models.CharField(max_length=100)
    issue_date = models.DateField()
    
    def __str__(self):
        return f"Паспорт {self.user.username}"