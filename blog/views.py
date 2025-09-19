from django.shortcuts import render, redirect
from .models import Blog
from .forms import BlogForm

# Create your views here.
def blog_list(request):
    blogs = Blog.objects.all() 
    return render(request, 'blog/blog_list.html', {'blogs': blogs})
    # return render(request, 'blog/blog_list.html', {})

def add_blog(request):
    if request.method == 'POST':
        form = BlogForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('blog_list')
    else:
        form = BlogForm()
    return render(request, 'blog/add_blog.html', {'form': form})    