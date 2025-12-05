from django.shortcuts import render,get_object_or_404, redirect
from .forms import PostCreateForm, CommentForm
from django.contrib.auth.decorators import login_required
from .models import Post
from django.views.decorators.http import require_POST

# Create your views here.
@login_required
def post_create(request):
    if request.method == 'POST':
        form = PostCreateForm(request.POST, files=request.FILES)
        if form.is_valid():
            new_form = form.save(commit=False)
            new_form.user = request.user
            new_form.save()
    
    form = PostCreateForm(data=request.GET)

    return render(request,"posts/create_post.html",{"form":form})

@login_required
def feed(request):
    if request.method == 'POST':
        comment_form = CommentForm(data=request.POST)
        new_comment = comment_form.save(commit=False)
        post_id = request.POST.get('post_id')
        post = get_object_or_404(Post, id= post_id)
        new_comment.post = post
        new_comment.save()
    
    comment_form = CommentForm()
    posts = Post.objects.all()
    return render(request, 'posts/feed.html', {'posts':posts, 'comment_form':comment_form})


def like_post(request):
    post_id = request.POST.get("post_id")
    post = get_object_or_404(Post, id = post_id)
    if post.liked_by.filter(id = request.user.id).exists():
        post.liked_by.remove(request.user)
    else:
        post.liked_by.add(request.user)
    return redirect("feed")
    
