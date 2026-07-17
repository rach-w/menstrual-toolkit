from django.contrib import admin

# Register your models here.
from .models import Post, Legislation

class PostAdmin(admin.ModelAdmin):
    list_display = ('organization', 'zipcode', 'status')
    list_filter = ("status",)
    search_fields = ['organization', 'description','state','zipcode']
    
class LegAdmin(admin.ModelAdmin):
    list_display = ('state', 'status', 'leg_topic')
    list_filter = ('status',"state")
    search_fields = ['state', 'leg_topic']

admin.site.register(Post, PostAdmin)
admin.site.register(Legislation, LegAdmin)
