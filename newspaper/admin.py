from django.contrib import admin
from newspaper.models import Post, Tag, Category, Advertisement, Contact, UserProfile, OurTeam, Comment, Newsletter
# Register your models here.

admin.site.register(Category)
admin.site.register(Tag)
admin.site.register(Post)
admin.site.register(Advertisement)
admin.site.register(Contact)
admin.site.register(UserProfile)
admin.site.register(OurTeam)
admin.site.register(Comment)
admin.site.register(Newsletter)