from django.urls import path
from . import views

urlpatterns = [
    path('create/', views.post_create, name="post_create"),
    path('feed/', views.feed, name="feed"),
    path('liked/', views.like_post, name="liked"),
    ]