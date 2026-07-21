from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.mixins import (
    LoginRequiredMixin,
    UserPassesTestMixin,
)
from django.db.models import Q
from django.shortcuts import (
    redirect,
    render,
)
from django.urls import reverse_lazy
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    UpdateView,
)

from .models import Post


class PostListView(ListView):
    model = Post
    template_name = "blog/post_list.html"
    context_object_name = "posts"
    paginate_by = 6

    def get_queryset(self):
        return (
            Post.objects
            .filter(
                status=Post.Status.PUBLISHED,
            )
            .select_related("author")
        )


class PostDetailView(DetailView):
    model = Post
    template_name = "blog/post_detail.html"
    context_object_name = "post"

    def get_queryset(self):
        posts = Post.objects.select_related(
            "author",
        )

        if self.request.user.is_authenticated:
            return posts.filter(
                Q(status=Post.Status.PUBLISHED)
                | Q(author=self.request.user)
            )

        return posts.filter(
            status=Post.Status.PUBLISHED,
        )


class MyPostsView(LoginRequiredMixin, ListView):
    model = Post
    template_name = "blog/my_posts.html"
    context_object_name = "posts"

    def get_queryset(self):
        return (
            Post.objects
            .filter(author=self.request.user)
            .select_related("author")
        )


class PostCreateView(LoginRequiredMixin, CreateView):
    model = Post
    fields = (
        "title",
        "content",
        "status",
    )
    template_name = "blog/post_form.html"

    def form_valid(self, form):
        form.instance.author = self.request.user

        return super().form_valid(form)


class AuthorRequiredMixin(
    LoginRequiredMixin,
    UserPassesTestMixin,
):
    raise_exception = True

    def test_func(self):
        post = self.get_object()

        return post.author == self.request.user


class PostUpdateView(
    AuthorRequiredMixin,
    UpdateView,
):
    model = Post
    fields = (
        "title",
        "content",
        "status",
    )
    template_name = "blog/post_form.html"


class PostDeleteView(
    AuthorRequiredMixin,
    DeleteView,
):
    model = Post
    template_name = "blog/post_confirm_delete.html"
    success_url = reverse_lazy("blog:my-posts")


def register(request):
    if request.user.is_authenticated:
        return redirect("blog:home")

    if request.method == "POST":
        form = UserCreationForm(
            request.POST,
        )

        if form.is_valid():
            user = form.save()

            login(
                request,
                user,
            )

            return redirect("blog:home")
    else:
        form = UserCreationForm()

    return render(
        request,
        "register.html",
        {
            "form": form,
        },
    )