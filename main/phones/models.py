from django.db import models


class Phone(models.Model):
    id = models.IntegerField(primary_key=True)
    name = models.CharField(max_length=100)
    image = models.URLField()
    price = models.IntegerField()
    release_date = models.DateTimeField()
    lte_exists = models.BooleanField(default=False)
    slug = models.SlugField(unique=True)
