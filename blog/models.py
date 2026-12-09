from django.db import models
from django.core.validators import MinLengthValidator as minlen , MaxLengthValidator as maxlen
from django.contrib.auth.models import User
from django.utils import timezone
from django.utils.timesince import timesince


# managers 
class PublishedManager (models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(status = PostModel.Status.PUBLISHED)

    def search (self , value):
        value = value.strip()
        query = (
            models.Q(title__icontains=value) |
            models.Q(description__icontains=value) |
            models.Q(author__username__icontains=value)
        )
        return self.filter(query)


# posts model 
class PostModel (models.Model):
    cover_image = models.ImageField(upload_to="posts/covers/")
    title = models.CharField(validators=[minlen(10) , maxlen(200)] , max_length=200)
    description = models.TextField(null=True , blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    author = models.ForeignKey(User , on_delete=models.CASCADE , related_name="posts")
    likes = models.ManyToManyField(User , related_name="likes" , blank=True)
    views_count = models.PositiveIntegerField(default=0)

    class Category(models.TextChoices):
        PROGRAMMING = "programming", "Programming"
        PYTHON = "python", "Python"
        DJANGO = "django", "Django"
        JAVASCRIPT = "javascript", "JavaScript"
        FRONTEND = "frontend", "Frontend"
        BACKEND = "backend", "Backend"
        DATABASE = "database", "Database"
        AI_ML = "ai_ml", "AI & Machine Learning"
        DATA_SCIENCE = "data_science", "Data Science"
        DEVOPS = "devops", "DevOps"
        CYBER_SECURITY = "cyber_security", "Cyber Security"
        WEB_DEVELOPMENT = "web_dev", "Web Development"
        MOBILE_DEVELOPMENT = "mobile_dev", "Mobile Development"
        SOFTWARE_ENGINEERING = "software_engineering", "Software Engineering"
        HARDWARE = "hardware", "Hardware & Embedded Systems"
        CAREER = "career", "Career & Job"
        TUTORIAL = "tutorial", "Tutorials"
        NEWS = "news", "Technology News"
        
    category = models.CharField(choices=Category.choices , max_length=30)

    class Status(models.TextChoices):
        DRAFT = "DR", "Draft"
        PUBLISHED = "PB", "Published"
        REJECTED = "RJ", "Rejected"

    status = models.CharField(choices=Status.choices , default=Status.DRAFT , max_length=2)

    def __str__ (self):
        return self.title

    @property
    def time_since_created(self):
        return f"{timesince(self.created_at, timezone.now())} ago"

    class Meta:
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["-created_at"])
        ]

    objects = models.Manager()
    pbs = PublishedManager()



# comment model 
class CommentModel (models.Model):
    post = models.ForeignKey(PostModel , on_delete=models.CASCADE , related_name="comments")
    user = models.ForeignKey(User , on_delete=models.CASCADE , related_name="comments")
    content = models.TextField(validators=[minlen(1) , maxlen(1000)])
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__ (self):
        return f"{self.post.id}/{self.user.pk}"

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=["-created_at"])
        ]