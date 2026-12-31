import unittest
import sys
import os
from unittest.mock import patch

# Add the src directory to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

from app import app
from models import Video, videos

class AppTestCase(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_index(self):
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Welcome to the Course Explainer', response.data)

    def test_index_has_no_stray_css_or_placeholder_text(self):
        response = self.app.get('/')
        self.assertNotIn(b'...existing code...', response.data)
        self.assertNotIn(b'box-sizing', response.data)
        self.assertNotIn(b'.site-header {', response.data)

    def test_course(self):
        response = self.app.get('/course/1')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Course Details', response.data)

    def test_course_shows_course_details(self):
        response = self.app.get('/course/2')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Web Development with Flask', response.data)
        self.assertIn(b'Jane Smith', response.data)
        self.assertIn(b'Routing', response.data)

    def test_course_not_found(self):
        for path in ('/course/0', '/course/4', '/course/abc'):
            self.assertEqual(self.app.get(path).status_code, 404, path)

    def test_videos_empty(self):
        with patch('views.videos', []):
            response = self.app.get('/videos')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'No videos yet', response.data)
        self.assertNotIn(b'<iframe', response.data)

    def test_videos_are_embedded(self):
        sample = [
            Video('Flask routing', 'abc123DEF_-', 'How URLs map to views.'),
            Video('Jinja templates', 'xyz789GHI_-', 'Rendering pages.'),
        ]
        with patch('views.videos', sample):
            response = self.app.get('/videos')
        self.assertEqual(response.status_code, 200)
        html = response.get_data(as_text=True)
        self.assertEqual(html.count('<iframe'), 2)
        for video in sample:
            self.assertIn(f'<h2>{video.title}</h2>', html)
            self.assertIn(video.description, html)
            self.assertIn(f'src="https://www.youtube-nocookie.com/embed/{video.youtube_id}"', html)
        self.assertNotIn('No videos yet', html)

    def test_video_title_is_escaped(self):
        with patch('views.videos', [Video('<script>alert(1)</script>', 'abc123DEF_-')]):
            response = self.app.get('/videos')
        self.assertNotIn(b'<script>', response.data)
        self.assertIn(b'&lt;script&gt;', response.data)

    def test_videos_link_in_navigation(self):
        for path in ('/', '/course/1', '/videos'):
            self.assertIn(b'<a href="/videos">Videos</a>', self.app.get(path).data, path)

    def test_video_list_is_valid(self):
        ids = [video.youtube_id for video in videos]
        self.assertEqual(len(ids), len(set(ids)), 'duplicate video ID')
        for video in videos:
            self.assertTrue(video.title)
            self.assertRegex(video.youtube_id, r'^[A-Za-z0-9_-]{11}$')

    def test_every_listed_video_is_on_the_page(self):
        html = self.app.get('/videos').get_data(as_text=True)
        self.assertEqual(html.count('<iframe'), len(videos))
        for video in videos:
            self.assertIn(f'src="{video.embed_url}"', html)

if __name__ == '__main__':
    unittest.main()