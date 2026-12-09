from django.urls import path
from . import views 

app_name = "blog"

urlpatterns = [
    path("" , views.posts_list_view , name="post_list")
]