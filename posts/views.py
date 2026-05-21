from django.shortcuts import render
from django.views.generic import ListView, DetailView

from .models import Post

# Create your views here.

class PostListView(ListView):
    paginate_by = 10
    
    def get_queryset(self):
        return Post.objects.filter(is_published=True).order_by('-created_at')
    

class PostDetailView(DetailView):
    model = Post
    
    def get_queryset(self):
        return Post.objects.filter(is_published=True)