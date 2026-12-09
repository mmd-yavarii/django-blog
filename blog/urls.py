from django.urls import path
from django.conf import settings
from django.conf.urls.static import static

from . import views 

app_name = "blog"

urlpatterns = [
    path("" , views.posts_list_view , name="post_list"), 
    path("post/<int:id>/", views.post_details_view, name="post_details"),
    path("like/<int:id>" , views.like_post_view , name="like_post"), 
    path("comment/<int:id>" , views.comment_post_view , name="comment_post"), 
    path("edit-post/<int:id>" , views.edit_post_view , name='edit_post'), 
    path('delete-post/<int:id>' , views.delete_post_view , name="delete_post")
]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )