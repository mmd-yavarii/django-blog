from django.contrib import admin
from django.utils.html import format_html
from django.urls import reverse
from django.contrib import messages

from .models import PostModel, CommentModel


# action for publish post 
@admin.action(description="publish posts")
def publish_action (self , request , queryset):
    if not request.user.is_staff:
        return self.message_user(request,"only staff can publish posts",level=messages.ERROR)    
    queryset.update(status = PostModel.Status.PUBLISHED)
    return self.message_user(request,"Posts published successfully!",level=messages.SUCCESS)


# action for reject post 
@admin.action(description="publish posts")
def reject_action (self , request , queryset):
    if not request.user.is_staff:
        return self.message_user(request,"only staff can publish posts",level=messages.ERROR)    
    queryset.update(status = PostModel.Status.REJECTED)
    return self.message_user(request,"Posts rejected successfully!",level=messages.SUCCESS)

# action for reject post 
@admin.action(description="publish posts")
def draft_action (self , request , queryset):
    if not request.user.is_staff:
        return self.message_user(request,"only staff can publish posts",level=messages.ERROR)    
    queryset.update(status = PostModel.Status.DRAFT)
    return self.message_user(request,"Posts changed into draft successfully!",level=messages.SUCCESS)



# admin panel for posts 
@admin.register(PostModel)
class PostAdmin(admin.ModelAdmin):
    list_display = ["title","author_link","status","category","time_since_created"]
    list_editable = ["status"]
    list_filter = ["status", "category"]
    search_fields = ["title", "description", "author__username"]
    actions = [publish_action, reject_action , draft_action]
    list_per_page = 20

    @admin.display(description="Author")
    def author_link(self, obj):
        url = reverse(
            "admin:auth_user_change",
            args=[obj.author.pk]
        )

        return format_html('<a href="{}">{}</a>',url,obj.author.username)



# Comment Admin

@admin.register(CommentModel)
class CommentAdmin(admin.ModelAdmin):
    list_display = ["id","post_link","user_link","short_content","created_at","updated_at"]
    list_filter = ["created_at","updated_at"]
    search_fields = ["content","user__username","post__title"]
    readonly_fields = ["created_at","updated_at"]
    ordering = ["-created_at"]
    list_per_page = 20

    @admin.display(description="Post")
    def post_link(self, obj):
        url = reverse("admin:blog_postmodel_change",args=[obj.post.pk])
        return format_html('<a href="{}">{}</a>',url,obj.post.title)


    @admin.display(description="User")
    def user_link(self, obj):
        url = reverse("admin:auth_user_change",args=[obj.user.pk])
        return format_html('<a href="{}">{}</a>',url,obj.user.username)

    @admin.display(description="Content")
    def short_content(self, obj):
        if len(obj.content) > 50:
            return obj.content[:50] + "..."
        return obj.content