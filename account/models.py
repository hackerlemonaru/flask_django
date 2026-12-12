from django.db import models
from werkzeug.security import generate_password_hash, check_password_hash



class User(models.Model):
    email = models.CharField(max_length=150, unique=True, null=True)
