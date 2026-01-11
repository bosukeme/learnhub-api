from django.db import models
from django.utils.text import slugify


class SluggedModel(models.Model):
    title = models.CharField(max_length=255)
    slug = models.SlugField(max_length=255, unique=True, blank=True)

    class Meta:
        abstract = True

    def generate_unique_slug(self, model_class):
        base_slug = slugify(self.title)
        slug = base_slug
        counter = 1

        while model_class.objects.filter(slug=slug).exists():
            slug = f"{base_slug}-{counter}"
            counter += 1

        return slug

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = self.generate_unique_slug(self.__class__)
        super().save(*args, **kwargs)
