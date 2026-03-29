from django.db import models
from django.contrib.auth.models import User
from django_extensions.db.fields import AutoSlugField

class Category(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name



class News(models.Model):
    title = models.CharField(max_length=255)
    slug = AutoSlugField(populate_from=['title'])
    content = models.TextField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='news')
    image = models.ImageField(default="blank.jpg", upload_to="news_images")
    reporter = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.title


class Bookmark(models.Model):
    """Model representing a user's favourite movie."""
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    news = models.ManyToManyField(News)

    def __str__(self):
        return self.user.username
