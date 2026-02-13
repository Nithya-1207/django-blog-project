from django.contrib import admin


# # Register your models here.
from django.contrib import admin
from .models import Post,AboutUs

class PostAdmin(admin.ModelAdmin):
   lists_display = ('title', 'content')
   search_fields = ('title', 'content')

admin.site.register(Post,PostAdmin)
admin.site.register(AboutUs)   
