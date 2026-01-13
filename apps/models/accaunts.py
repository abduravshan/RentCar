import random
from django.db.models import Model, EmailField, CharField, BooleanField, DateTimeField


from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    email = models.EmailField(unique=True)
    verification_code = models.CharField(max_length=6, blank=True, null=True)



class EmailVerification(Model):
    email = EmailField(unique=True)
    code = CharField(max_length=6)
    is_verified = BooleanField(default=False)
    created_at = DateTimeField(auto_now_add=True)

    def generate_code(self):
        self.code = str(random.randint(100000, 999999))
        self.save()
