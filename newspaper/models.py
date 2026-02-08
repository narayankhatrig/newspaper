from django.db import models

# Create your models here.


class TimeStampModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        abstract = True # Don't create table in DB
    

class Category(TimeStampModel):
    name = models.CharField(max_length=100)
    icon = models.CharField(max_length=100, null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    
    def __str__(self):
        return self.name
    
    class Meta:
        ordering = ["name"] # Category.objects.all()
        verbose_name = "category"
        verbose_name_plural = "Categories"
        

class Tag(TimeStampModel):
    name = models.CharField(max_length=100)
    
    def __str__(self):
        return self.name

class Post(TimeStampModel):
    STATUS_CHOICES = [
        ("active", "Active"),
        ("in_active", "Inactive"),
    ]
    title = models.CharField(max_length=200)
    content = models.TextField()
    featured_image = models.ImageField(upload_to="post_images/%Y/%m/%d", blank=False)
    author = models.ForeignKey("auth.User", on_delete=models.CASCADE)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="active")
    views_count = models.PositiveBigIntegerField(default=0)
    is_breaking_news = models.BooleanField(default=False)
    published_at = models.DateTimeField(null=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    tag = models.ManyToManyField(Tag)
    
    def __str__(self):
        return self.title
    

class Advertisement(TimeStampModel):
    title = models.CharField(max_length=100)
    image = models.ImageField(upload_to="advertisements/%Y/%m/%d", blank=False)
    
    def __str__(self):
        return self.title
    

class Contact(TimeStampModel):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    
    def __str__(self):
        return self.name
    
    class Meta:
        ordering = ["created_at"]
        

# User - Profile relation
# 1 user can have 1 profile -> 1
# 1 profile is associated to 1 user => 1

class UserProfile(TimeStampModel):
    user = models.OneToOneField("auth.User", on_delete=models.CASCADE)
    image = models.ImageField(upload_to="user_images/%Y/%m/%d", blank=False)
    address = models.CharField(max_length=200)
    biography = models.TextField()
    
    def __str__(self):
        return self.user.username
    

# about us
class OurTeam(TimeStampModel):
    name = models.CharField(max_length=100)
    position = models.CharField(max_length=100)
    image = models.ImageField(upload_to="team_images/%Y/%m/%d", blank=False)
    description = models.TextField()
    
    def __str__(self):
        return self.name


#Comment - Post
# 1 post can have M comments => M
# 1 comment is associated with only 1 post => 1
# 1- M relationship => Foreignkey => Many

# Comment - User
# 1 user can post M comments => M
# 1 comment is associated to only 1 user => 1
# 1-M relationship => ForeignKey => Many

class Comment(TimeStampModel):
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    user = models.ForeignKey("auth.User", on_delete=models.CASCADE)
    content = models.TextField()
    
    def __str__(self):
        return f"Comment by {self.user.username} on {self.post.title}"
    

class Newsletter(TimeStampModel):
    email = models.EmailField(unique=True)
    
    def __str__(self):
        return self.email
    

    



    

        
    

    

## 1 - 1 Relationship
# 1 user can have 1 profile => 1
# 1 profile is associated to 1 user => 1
# OneToOneField() => can be used in any model

## 1 - M Relationship
# 1 user can have M post => M
# 1 post is associated to only 1 user => 1
# In django, use ForeignKey() => Must be used in Many side

# 1 category can have M posts => M
# 1 post is associated to only 1 category => 1
# so use ForeignKey() in category

# 1 tag can have M posts => M
# 1 post can have M tags => M
# so use ManyToManyField() in any Model

## M - M Relationship
# 1 student can learn from M teachers => M
# 1 teacher can teach M students => M
# ManyToManyField() => can be used in any model

# 1 post can be associated to only 1 category => 1
# 1 category can contains M posts => M
# 1-M => USE ForeignKey() in category side

# 1 author can post M post => M
# 1 post is associated to 1 author => 1
# use ForeignKey() in M side i.e., post
