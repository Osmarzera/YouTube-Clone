from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Video, VideoLike


class VideoAppTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="tester",
            email="tester@example.com",
            password="password123"
        )
        self.video = Video.objects.create(
            user=self.user,
            title="Test video",
            description="A sample video",
            file_id="test123",
            video_url="https://example.com/videos/test.mp4",
            thumbnail_url="https://example.com/thumbnails/test.jpg",
        )

    def test_video_model_string_and_url_properties(self):
        self.assertEqual(str(self.video), "Test video")
        self.assertIn("/ik-thumbnail.jpg", self.video.generated_thumbnail_url)
        self.assertIn("tr=q-50,f-auto", self.video.optimized_url)
        self.assertIn("ik-master.m3u8", self.video.streaming_url)
        self.assertIn("tr=", self.video.display_thumbnail_url)

    def test_video_list_view_returns_videos(self):
        response = self.client.get(reverse("videos:list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.video.title)

    def test_video_detail_view_increments_views(self):
        self.assertEqual(self.video.views, 0)
        response = self.client.get(reverse("videos:detail", args=[self.video.id]))
        self.video.refresh_from_db()
        self.assertEqual(response.status_code, 200)
        self.assertEqual(self.video.views, 1)

    def test_channel_view_shows_channel_videos(self):
        response = self.client.get(reverse("videos:channel", args=[self.user.username]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.video.title)

    def test_upload_page_requires_login(self):
        response = self.client.get(reverse("videos:upload"))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("accounts:login"), response.url)

    def test_video_vote_creates_like_and_updates_counts(self):
        self.client.login(username="tester", password="password123")
        response = self.client.post(
            reverse("videos:vote", args=[self.video.id]),
            {"vote": "like"}
        )
        self.assertEqual(response.status_code, 200)
        self.video.refresh_from_db()
        self.assertEqual(self.video.likes, 1)
        self.assertEqual(self.video.dislikes, 0)
        self.assertEqual(
            VideoLike.objects.filter(user=self.user, video=self.video).count(),
            1
        )
