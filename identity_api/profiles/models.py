from django.db import models
from django.contrib.auth.models import User
from cryptography.fernet import Fernet
from django.conf import settings

cipher = Fernet(settings.FERNET_KEY)


class Patient(models.Model):

    legal_name = models.TextField()

    encrypted_id = models.TextField()

    assigned_doctors = models.ManyToManyField(
        User,
        blank=True,
        related_name="assigned_patients"
    )

    def save(self, *args, **kwargs):

        if self.pk is None:
            self.encrypted_id = cipher.encrypt(
                b"123456789"
            ).decode()

        super().save(*args, **kwargs)

class AdministrativeProfile(models.Model):

    patient = models.OneToOneField(
        Patient,
        on_delete=models.CASCADE
    )

    legal_name = models.CharField(max_length=100)
    date_of_birth = models.DateField()
    address = models.CharField(max_length=100)
    insurance = models.CharField(max_length=100)


class ClinicalProfile(models.Model):

    patient = models.OneToOneField(
        Patient,
        on_delete=models.CASCADE
    )

    preferred_name = models.CharField(max_length=50)
    allergy = models.CharField(max_length=100)
    blood_type = models.CharField(max_length=10)


class ResearchProfile(models.Model):

    patient = models.OneToOneField(
        Patient,
        on_delete=models.CASCADE
    )

    anonymous_id = models.CharField(max_length=50)
    age = models.IntegerField()



class AuditLog(models.Model):

    user=models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    action=models.CharField(max_length=100)

    created=models.DateTimeField(
        auto_now_add=True
    )