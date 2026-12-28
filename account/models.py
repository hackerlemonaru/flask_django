from django.db import models
from werkzeug.security import generate_password_hash, check_password_hash



class User(models.Model):
    email = models.CharField(max_length=150, unique=True, null=True)
    password_hash = models.CharField(max_length=128, null=False)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "user"

    @property
    def password(self):
        raise AttributeError("password is not a readable attribute")

    @password.setter
    def password(self, password):
