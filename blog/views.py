from django.shortcuts import render




def posts_list_view (request):
    return render(request , 'post_list.html')