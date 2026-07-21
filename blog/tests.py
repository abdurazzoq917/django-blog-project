from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Post


User = get_user_model()


class BlogTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="ali",
            password="TestPassword123",
        )

        self.published_post = Post.objects.create(
            title="Published post",
            content="Published content",
            author=self.user,
            status=Post.Status.PUBLISHED,
        )

        self.draft_post = Post.objects.create(
            title="Draft post",
            content="Draft content",
            author=self.user,
            status=Post.Status.DRAFT,
        )

    def test_home_shows_only_published_posts(self):
        response = self.client.get(
            reverse("blog:home"),
        )

        self.assertContains(
            response,
            "Published post",
        )

        self.assertNotContains(
            response,
            "Draft post",
        )

    def test_anonymous_user_cannot_create_post(self):
        response = self.client.get(
            reverse("blog:post-create"),
        )

        expected_login_url = (
            f"{reverse('login')}"
            f"?next={reverse('blog:post-create')}"
        )

        self.assertRedirects(
            response,
            expected_login_url,
        )

    def test_author_can_open_draft(self):
        self.client.login(
            username="ali",
            password="TestPassword123",
        )

        response = self.client.get(
            self.draft_post.get_absolute_url(),
        )

        self.assertEqual(
            response.status_code,
            200,
        )