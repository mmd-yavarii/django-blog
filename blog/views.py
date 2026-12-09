from django.shortcuts import render , get_object_or_404, redirect
from django.views.decorators.http import require_GET, require_POST , require_http_methods
from django.contrib.auth.decorators import login_required

from .models import PostModel , CommentModel

from .forms import CommentForm


# posts list and search 
@require_GET
def posts_list_view(request):
    posts = PostModel.pbs.all()
    search = request.GET.get("search", "").strip()

    if search:
        posts =  PostModel.pbs.search(search)
    else:
        posts = PostModel.pbs.all()

    return render(request, "post_list.html", {"posts": posts,})


# post details 
@require_GET
def post_details_view (request , id):
    post = get_object_or_404(PostModel , id=id)
    return render(request , "post_details.html" , {"post" : post , "form" : CommentForm()})


# like post 
@require_POST
@login_required(login_url="accounts:login")
def like_post_view (request , id):
    post = get_object_or_404(PostModel , id=id, status=PostModel.Status.PUBLISHED)

    if post.likes.filter(id=request.user.id).exists():
        post.likes.remove(request.user)
    else:
        post.likes.add(request.user)

    return redirect("blog:post_details", id=id)


# add comment post 
@require_POST
@login_required(login_url="accounts:login")
def comment_post_view (request , id):
    post = get_object_or_404(PostModel , id=id)
    form = CommentForm(request.POST)
    if form.is_valid():
        comment = form.save(commit=False)
        comment.post = post
        comment.user = request.user
        comment.save()
    
    return redirect("blog:post_details", id=id)


# add new post 
@require_http_methods(["GET" , "POST"])
@login_required(login_url="accounts:login")
def add_new_post_view (request):
    pass


# edit posts
@require_http_methods(["GET" , "POST"])
@login_required(login_url="accounts:login")
def edit_post_view (request , id):
    pass


# delete 
@require_POST
@login_required(login_url="accounts:login")
def delete_post_view (request , id):
    post = get_object_or_404(PostModel , id=id)
    if post.author == request.user:
        post.delete()
        return redirect("accounts:profile")