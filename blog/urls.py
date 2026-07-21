from django.urls import path

from .views import (
    MyPostsView,
    PostCreateView,
    PostDeleteView,
    PostDetailView,
    PostListView,
    PostUpdateView,
)


app_name = "blog"


urlpatterns = [
    path(
        "",
        PostListView.as_view(),
        name="home",
    ),
    path(
        "my-posts/",
        MyPostsView.as_view(),
        name="my-posts",
    ),
    path(
        "post/new/",
        PostCreateView.as_view(),
        name="post-create",
    ),
    path(
        "post/<int:pk>/",
        PostDetailView.as_view(),
        name="post-detail",
    ),
    path(
        "post/<int:pk>/edit/",
        PostUpdateView.as_view(),
        name="post-update",
    ),
    path(
        "post/<int:pk>/delete/",
        PostDeleteView.as_view(),
        name="post-delete",
    ),
]