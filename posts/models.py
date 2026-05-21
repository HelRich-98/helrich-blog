from django.db import models
from django.utils.text import slugify
from django.urls import reverse

# Create your models here.

class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name

class Post(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField()
    content = models.TextField()
    excerpt = models.TextField(blank=True, null=True)
    category = models.ForeignKey(
        Category, 
        on_delete=models.CASCADE, 
        blank=True, 
        null=True, 
        related_name="posts",
    )
    thumbnail = models.ImageField(upload_to="thumbnails/", blank=True, null=True)
    tags = models.CharField(max_length=200, blank=True, null=True)
    is_published = models.BooleanField(default=False)
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("posts:post_detail", kwargs={"slug": self.slug})