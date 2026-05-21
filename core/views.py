from django.shortcuts import render

from posts.models import Post

# Create your views here.

def home(request):
    posts = Post.objects.filter(is_published=True).order_by('-created_at')[:6]
    return render(request, 'core/home.html', {'post_list': posts})