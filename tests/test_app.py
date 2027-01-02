import unittest
import sys
import os
from unittest.mock import patch

# Add the src directory to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

from app import app
from models import Contact, Course, SocialLink, Video, contact, courses, videos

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

    def test_index_links_each_course_by_title(self):
        html = self.app.get('/').get_data(as_text=True)
        for course_id, course in enumerate(courses, start=1):
            self.assertIn(f'<a href="/course/{course_id}">{course.title}</a>', html)
        self.assertNotIn('>Course 1<', html)

    def test_index_cards_show_course_details(self):
        html = self.app.get('/').get_data(as_text=True)
        self.assertEqual(html.count('course-card'), len(courses))
        for course in courses:
            for text in (course.description, course.instructor, course.duration, *course.topics):
                self.assertIn(text, html)

    def test_index_hero_actions(self):
        html = self.app.get('/').get_data(as_text=True)
        self.assertIn('href="#courses">Browse courses</a>', html)
        self.assertIn('id="courses"', html)
        self.assertIn('href="/videos">Watch videos</a>', html)

    def test_index_without_courses(self):
        with patch('views.courses', []):
            html = self.app.get('/').get_data(as_text=True)
        self.assertIn('No courses yet', html)
        self.assertNotIn('course-card', html)

    def test_index_course_without_topics(self):
        with patch('views.courses', [Course('Solo', 'One.', 'Ada Example', '1 week')]):
            html = self.app.get('/').get_data(as_text=True)
        self.assertIn('Solo', html)
        self.assertNotIn('topic-list', html)

    def test_pages_share_the_same_frame(self):
        for path in ('/', '/course/1', '/videos', '/contact'):
            with self.subTest(path=path):
                html = self.app.get(path).get_data(as_text=True)
                self.assertIn('<a class="site-title" href="/">Course Explainer</a>', html)
                self.assertIn('<main class="container">', html)
                self.assertEqual(html.count('<h1'), 1)

    def test_course_page_layout(self):
        html = self.app.get('/course/2').get_data(as_text=True)
        self.assertIn('<dd>Jane Smith</dd>', html)
        self.assertIn('<dd>6 weeks</dd>', html)
        self.assertIn('Topics Covered', html)

    def test_course_page_without_topics(self):
        with patch('views.courses', [Course('Solo', 'One.', 'Ada Example', '1 week')]):
            html = self.app.get('/course/1').get_data(as_text=True)
        self.assertIn('<h1>Solo</h1>', html)
        self.assertNotIn('Topics Covered', html)

    def test_index_is_a_single_html_document(self):
        html = self.app.get('/').get_data(as_text=True)
        self.assertEqual(html.count('<!DOCTYPE html>'), 1)

    def test_go_course(self):
        response = self.app.get('/course/4')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Introduction to Go', response.data)
        self.assertIn(b'Goroutines and channels', response.data)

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
        for path in ('/course/0', f'/course/{len(courses) + 1}', '/course/abc'):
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

    def get_contact_html(self, **fields):
        with patch('views.contact', Contact(**fields)):
            response = self.app.get('/contact')
        self.assertEqual(response.status_code, 200)
        return response.get_data(as_text=True)

    def test_contact_shows_details_and_social_links(self):
        html = self.get_contact_html(
            name='Ada Example',
            email='ada@example.com',
            address_lines=['1 Sample Street', 'Sampletown', 'Sampleland'],
            social_links=[
                SocialLink('LinkedIn', 'https://example.com/in/ada'),
                SocialLink('GitHub', 'https://example.com/gh/ada'),
            ],
        )
        self.assertIn('<title>Contact</title>', html)
        self.assertIn('<dd>Ada Example</dd>', html)
        self.assertIn('<a href="mailto:ada@example.com">ada@example.com</a>', html)
        for line in ('1 Sample Street', 'Sampletown', 'Sampleland'):
            self.assertIn(line, html)
        self.assertIn('<a href="https://example.com/in/ada">LinkedIn</a>', html)
        self.assertIn('<a href="https://example.com/gh/ada">GitHub</a>', html)
        self.assertNotIn('not available yet', html)

    def test_contact_omits_missing_fields(self):
        fields = {
            'name': 'Ada Example',
            'email': 'ada@example.com',
            'address_lines': ['1 Sample Street'],
            'social_links': [SocialLink('GitHub', 'https://example.com/gh/ada')],
        }
        markers = {
            'name': '<dt>Name</dt>',
            'email': '<dt>Email</dt>',
            'address_lines': '<dt>Address</dt>',
            'social_links': 'Social media',
        }
        for missing in fields:
            with self.subTest(missing=missing):
                html = self.get_contact_html(**{k: v for k, v in fields.items() if k != missing})
                for field, marker in markers.items():
                    if field == missing:
                        self.assertNotIn(marker, html)
                    else:
                        self.assertIn(marker, html)
                self.assertNotIn('not available yet', html)

    def test_contact_with_only_social_links(self):
        html = self.get_contact_html(social_links=[SocialLink('GitHub', 'https://example.com/gh/ada')])
        self.assertIn('Social media', html)
        self.assertNotIn('<dl', html)
        self.assertNotIn('not available yet', html)

    def test_contact_empty(self):
        html = self.get_contact_html()
        self.assertIn('<h1>Contact</h1>', html)
        self.assertIn('Contact details are not available yet', html)
        self.assertNotIn('<dl', html)
        self.assertNotIn('Social media', html)

    def test_contact_values_are_escaped(self):
        bad = '<script>alert(1)</script>'
        html = self.get_contact_html(name=bad, email=bad, address_lines=[bad],
                                     social_links=[SocialLink(bad, 'https://example.com/"' + bad)])
        self.assertNotIn('<script>', html)
        self.assertIn('&lt;script&gt;', html)

    def test_contact_link_in_navigation(self):
        for path in ('/', '/course/1', '/videos', '/contact'):
            self.assertIn(b'<a href="/contact">Contact</a>', self.app.get(path).data, path)

    def test_listed_social_links_are_valid(self):
        for link in contact.social_links:
            self.assertTrue(link.name)
            self.assertRegex(link.url, r'^https://\S+$')

if __name__ == '__main__':
    unittest.main()