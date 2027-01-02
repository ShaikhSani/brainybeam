from django.db import models


class FarmerEnterprise(models.Model):

    name = models.CharField(max_length=200)

    description = models.TextField()

    location = models.CharField(max_length=200)

    products = models.CharField(max_length=300)

    image = models.ImageField(
        upload_to='farmers/',
        blank=True,
        null=True
    )

    is_approved = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name